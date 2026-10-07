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


MAX_LEN, MAX_DISP, CHAIN = 0x10110, 0x1000, 64


def _token(length, disp):
    d = disp - 1
    if length <= 16:
        return bytes([(length - 1) << 4 | d >> 8, d & 0xFF])
    if length <= 0x110:
        n = length - 0x11
        return bytes([n >> 4, (n & 0xF) << 4 | d >> 8, d & 0xFF])
    n = length - 0x111
    return bytes([0x10 | n >> 12, (n >> 4) & 0xFF, (n & 0xF) << 4 | d >> 8, d & 0xFF])


def compress(data: bytes) -> bytes:
    """Greedy LZ11 with 3-byte hash chains (last CHAIN candidates). Never emits distance 1."""
    n = len(data)
    if not 0 < n < 1 << 24:
        raise ValueError('LZ11 needs 1..16M bytes')
    out = bytearray(b'\x11' + n.to_bytes(3, 'little'))
    chains = {}
    i = 0

    def remember(pos):
        if pos + 3 <= n:
            chains.setdefault(data[pos:pos + 3], []).append(pos)

    while i < n:
        flag_at = len(out)
        out.append(0)
        for bit in range(8):
            if i >= n:
                break
            best_len = best_disp = 0
            limit = min(n - i, MAX_LEN)
            for j in reversed(chains.get(data[i:i + 3], ())[-CHAIN:]):
                disp = i - j
                if disp > MAX_DISP:
                    break
                if disp < 2:
                    continue
                length = 3
                while length < limit and data[j + length] == data[i + length]:
                    length += 1
                if length > best_len:
                    best_len, best_disp = length, disp
                    if length == limit:
                        break
            if best_len >= 3:
                out[flag_at] |= 0x80 >> bit
                out += _token(best_len, best_disp)
                for k in range(i, i + best_len):
                    remember(k)
                i += best_len
            else:
                out.append(data[i])
                remember(i)
                i += 1
    return bytes(out)
