r"""Custom nested PAK archive (main.pak).

Header: 'PAK\0', u16 flags, u16 count, u32 hash, then
  normal  (flags & 0x10 == 0): u32 data_start; entries at 0x10, 9 bytes: u8 flag, u32 hash, u32 end
  compact (flags & 0x10):      u16 data_start; entries at 0x0E, 7 bytes: u8 flag, u32 hash, u16 end
Offsets are relative to the PAK start; entry i spans [previous end or data_start, end).
Entry flag 1 = payload is LZ11. A payload starting with 'PAK\0' is a nested PAK.
"""
import struct
from dataclasses import dataclass

import lz11

MAGIC = b'PAK\0'


@dataclass
class Entry:
    flag: int
    hash: int
    data: 'Pak | bytes'      # nested Pak, or the stored (possibly compressed) bytes


@dataclass
class Pak:
    flags: int
    hash: int
    pad: bytes               # bytes between the entry table and data_start
    entries: list
    tail: bytes              # bytes after the last entry


def _layout(flags):
    """(entry format, entry size, data_start format, entry table offset)"""
    return ('<BIH', 7, '<H', 14) if flags & 0x10 else ('<BII', 9, '<I', 16)


def parse(b) -> Pak:
    b = memoryview(b)
    flags, count, h = struct.unpack_from('<HHI', b, 4)
    fmt, size, start_fmt, head = _layout(flags)
    start, = struct.unpack_from(start_fmt, b, 12)
    pad = bytes(b[head + size * count:start])
    entries = []
    for i in range(count):
        flag, eh, end = struct.unpack_from(fmt, b, head + size * i)
        blob = b[start:end]
        entries.append(Entry(flag, eh, parse(blob) if blob[:4] == MAGIC else bytes(blob)))
        start = end
    return Pak(flags, h, pad, entries, bytes(b[start:]))


def build(p: Pak, path=()) -> bytes:
    fmt, size, start_fmt, head = _layout(p.flags)
    blobs = [build(e.data, path + (i,)) if isinstance(e.data, Pak) else e.data
             for i, e in enumerate(p.entries)]
    start = head + size * len(p.entries) + len(p.pad)
    limit = 0xFFFF if p.flags & 0x10 else 0xFFFFFFFF
    table = bytearray()
    end = start
    for e, blob in zip(p.entries, blobs):
        end += len(blob)
        if end > limit:
            # A compact PAK that outgrew 16-bit offsets is rewritten in the normal layout;
            # the engine reads the flags per PAK (boot-tested on (2,14) in DeSmuME).
            p.flags &= ~0x10
            p.pad = bytes(-(16 + 9 * len(p.entries)) % 4)
            return build(p, path)
        table += struct.pack(fmt, e.flag, e.hash, end)
    return b''.join([MAGIC, struct.pack('<HHI', p.flags, len(p.entries), p.hash),
                     struct.pack(start_fmt, start), table, p.pad, *blobs, p.tail])


def entry(p: Pak, path) -> Entry:
    for i in path[:-1]:
        p = p.entries[i].data
    return p.entries[path[-1]]


def read(p: Pak, path) -> bytes:
    e = entry(p, path)
    return lz11.decompress(e.data) if e.flag == 1 else e.data


WRITES = set()                         # every leaf path written; build.py logs it for romcheck


def write(p: Pak, path, data: bytes):
    WRITES.add(tuple(path))
    e = entry(p, path)
    if e.flag == 1 and lz11.decompress(e.data) == data:
        return  # unchanged: keep the original bytes, recompressed they would ship as patch data (D35)
    blob = lz11.compress(data) if e.flag == 1 else data
    e.data = blob + bytes(-len(blob) % 4)


def leaves(p: Pak, path=()):
    for i, e in enumerate(p.entries):
        if isinstance(e.data, Pak):
            yield from leaves(e.data, path + (i,))
        else:
            yield path + (i,), e
