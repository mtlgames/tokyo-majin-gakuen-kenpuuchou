"""Nintendo LZ11 (first byte 0x11, u24 decompressed size)."""


def decompress(b: bytes, limit: int | None = None) -> bytes:
    if b[0] != 0x11:
        raise ValueError('not LZ11')
    n = int.from_bytes(b[1:4], 'little')
    if limit is not None:
        n = min(n, limit)
    out = bytearray()
    i = 4
    while len(out) < n:
        flags = b[i]
        i += 1
        for bit in range(8):
            if len(out) >= n:
                break
            if not flags & (0x80 >> bit):
                out.append(b[i])
                i += 1
                continue
            t = b[i] >> 4
            if t == 0:
                length = (((b[i] & 0xF) << 4) | (b[i + 1] >> 4)) + 0x11
                disp = (((b[i + 1] & 0xF) << 8) | b[i + 2]) + 1
                i += 3
            elif t == 1:
                length = (((b[i] & 0xF) << 12) | (b[i + 1] << 4) | (b[i + 2] >> 4)) + 0x111
                disp = (((b[i + 2] & 0xF) << 8) | b[i + 3]) + 1
                i += 4
            else:
                length = t + 1
                disp = (((b[i] & 0xF) << 8) | b[i + 1]) + 1
                i += 2
            for _ in range(length):
                out.append(out[-disp])
    return bytes(out[:n])


def compress(data: bytes) -> bytes:
    # ponytail: literal-only LZ11 (~12.5% bigger than raw); write a real matcher if ROM space runs out
    if not 0 < len(data) < 1 << 24:
        raise ValueError('LZ11 needs 1..16M bytes')
    out = bytearray(b'\x11' + len(data).to_bytes(3, 'little'))
    for i in range(0, len(data), 8):
        out.append(0)
        out += data[i:i + 8]
    return bytes(out)
