"""Add proportional Latin glyphs to the 12px dialogue NFTR fonts.

NFTR: 'RTFN', u32 file size @8, u16 header size @0xC, u16 block count @0xE, then blocks
[magic, u32 size, ...]. FINF @0x10 holds pointers (block start + 8) to CGLP @+0x10, CWDH @+0x14,
CMAP @+0x18. CGLP: cell w @+8, h @+9, u16 bytes/glyph @+0xA, 2bpp bitmaps @+0x10 (MSB-first).
CWDH: u16 first @+8, last @+0xA, u32 next @+0xC, 3 bytes/glyph @+0x10 (left, glyph width, advance).
CMAP: u16 first @+8, last @+0xA, u16 type @+0xC, u32 next @+0x10, data @+0x14. Codes are Unicode.
"""
import struct

import glyphs
import lz11
import pak

STROKE, SHADOW, CORNER = 1, 2, 3     # palette indices used by the game's glyphs (stroke + drop shadow)


def _pad(b):
    return bytearray(b) + bytes(-len(b) % 4)


def _blocks(x):
    hs, n = struct.unpack_from('<HH', x, 0xC)
    p, out = hs, []
    for _ in range(n):
        size, = struct.unpack_from('<I', x, p + 4)
        out.append([bytes(x[p:p + 4]), bytearray(x[p:p + size])])
        p += size
    return bytes(x[:hs]), out


def _block(x, magic):
    _, blocks = _blocks(x)
    return next(b for t, b in blocks if t == magic)


def info(x):
    cglp, cwdh = _block(x, b'PLGC'), _block(x, b'HDWC')
    return cglp[8], cglp[9], struct.unpack_from('<H', cwdh, 0xA)[0] + 1


def glyph(x, i):
    cglp = _block(x, b'PLGC')
    cs, = struct.unpack_from('<H', cglp, 0xA)
    return bytes(cglp[0x10 + i * cs:0x10 + (i + 1) * cs])


def widths(x, i):
    return tuple(_block(x, b'HDWC')[0x10 + 3 * i:0x13 + 3 * i])


def render(rows, cell_w, cell_h):
    h, w = len(rows), len(rows[0])

    def ink(x, y):
        return 0 <= y < h and 0 <= x < w and rows[y][x] == '#'

    px = [STROKE if ink(x, y) else SHADOW if ink(x - 1, y) or ink(x, y - 1)
          else CORNER if ink(x - 1, y - 1) else 0
          for y in range(cell_h) for x in range(cell_w)]
    px += [0] * (-len(px) % 4)
    return bytes(px[i] << 6 | px[i + 1] << 4 | px[i + 2] << 2 | px[i + 3] for i in range(0, len(px), 4))


def lookup(x, code):
    p, = struct.unpack_from('<I', x, 0x10 + 0x18)
    while p:
        b = p - 8
        first, last, typ = struct.unpack_from('<HHH', x, b + 8)
        nxt, = struct.unpack_from('<I', x, b + 0x10)
        d = b + 0x14
        if first <= code <= last:
            if typ == 0:
                return struct.unpack_from('<H', x, d)[0] + code - first
            if typ == 1:
                g, = struct.unpack_from('<H', x, d + 2 * (code - first))
                if g != 0xFFFF:
                    return g
            else:
                for k in range(struct.unpack_from('<H', x, d)[0]):
                    c, g = struct.unpack_from('<HH', x, d + 2 + 4 * k)
                    if c == code:
                        return g
        p = nxt
    return None


def add_glyphs(x, new):
    head, blocks = _blocks(x)
    tags = [t for t, _ in blocks]
    finf, cglp, cwdh = (blocks[tags.index(t)][1] for t in (b'FNIF', b'PLGC', b'HDWC'))
    cs, = struct.unpack_from('<H', cglp, 0xA)
    first, last = struct.unpack_from('<HH', cwdh, 8)
    if first != 0:
        raise ValueError('expected a single CWDH block covering all glyphs')
    n = last + 1
    codes = sorted(new)
    cglp[:] = _pad(cglp[:0x10 + n * cs] + b''.join(new[c][0] for c in codes))
    cwdh[:] = _pad(cwdh[:0x10 + 3 * n] + b''.join(bytes(new[c][1:]) for c in codes))
    struct.pack_into('<H', cwdh, 0xA, n + len(codes) - 1)
    cmap = _pad(b'PAMC' + bytes(4) + struct.pack('<HHHHIH', 0, 0xFFFF, 2, 0, 0, len(codes))
                + b''.join(struct.pack('<HH', c, n + k) for k, c in enumerate(codes)))
    old_cmaps = [b for t, b in blocks if t == b'PAMC']
    blocks.append([b'PAMC', cmap])
    offs, p = [], len(head)
    for _, b in blocks:
        struct.pack_into('<I', b, 4, len(b))
        offs.append(p)
        p += len(b)
    ptr = {id(b): o + 8 for (_, b), o in zip(blocks, offs)}
    struct.pack_into('<III', finf, 0x10, ptr[id(cglp)], ptr[id(cwdh)], ptr[id(cmap)])
    chain = [cmap] + old_cmaps                 # ours is searched first, then the original chain
    for a, b in zip(chain, chain[1:] + [None]):
        struct.pack_into('<I', a, 0x10, ptr[id(b)] if b is not None else 0)
    hdr = bytearray(head)
    struct.pack_into('<I', hdr, 8, p)
    struct.pack_into('<H', hdr, 0xE, len(blocks))
    return bytes(hdr) + b''.join(b for _, b in blocks)


def patch_all(p):
    """Add the Latin glyphs to every dialogue-size font (cell width 12, >= 1000 glyphs).
    Fonts inside compact PAKs are skipped: literal-only LZ11 would overflow their 16-bit offsets."""
    done = []
    for path, e in pak.leaves(p):
        parent = pak.entry(p, path[:-1]).data if len(path) > 1 else p
        head = lz11.decompress(e.data, 4) if e.flag == 1 else e.data[:4]
        if head != b'RTFN':
            continue
        x = pak.read(p, path)
        w, h, n = info(x)
        if w != 12 or n < 1000:
            continue
        if parent.flags & 0x10:
            print('skipped font in compact PAK:', path)   # ponytail: needs a real LZ11 matcher if it matters
            continue
        new = {ord(glyphs.game_char(c)): (render(g.rows, w, h), 0, len(g.rows[0]) + 1, g.advance)
               for c, g in glyphs.LATIN.items()}
        pak.write(p, path, add_glyphs(x, new))
        done.append(path)
    return done
