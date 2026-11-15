"""Battle-start banners (place, victory goal): flaming 3D quads, one 256x256 4bpp texture per battle in
PAK (2, 15, k), k = 1..57 in the order of the stage table (3, 1, 0). Leaf (k, 1, 0): 12-byte header (word
0x2ED00000 = TEXIMAGE_PARAM size 256x256, 16 colours, colour 0 transparent) + NitroSDK RLE (0x30); palette
(k, 2, 0): u32 16 + 16 BGR555, its own per battle. (2, 15, 0) holds the flame frames.

The banners sit where the sprite version 2/4/12 has them (bgtext.json "cells"); the Japanese is erased the same
way (ink and its shadow -> a dark fill, the texture dimmed) and English goes on in the game's pixel font, one
colour per line from red to yellow like the original brush text. Text: script/bgtext.json "banners".
"""
import json

import bgtext
import pak

BANNERS = (2, 15)
BOXES = {'left': (10, 38, 62, 174), 'right': (194, 18, 246, 158)}
LH = 12
RED, YELLOW = (230, 40, 0), (255, 240, 0)
W = 256


def unrle(b: bytes) -> bytes:
    n, out, i = int.from_bytes(b[1:4], 'little'), bytearray(), 4
    while len(out) < n:
        f = b[i]
        i += 1
        if f & 0x80:
            out += bytes([b[i]]) * ((f & 0x7f) + 3)
            i += 1
        else:
            out += b[i:i + (f & 0x7f) + 1]
            i += (f & 0x7f) + 1
    return bytes(out[:n])


def rle(data: bytes) -> bytes:
    out, lit, i = bytearray(b'\x30' + len(data).to_bytes(3, 'little')), bytearray(), 0

    def flush():
        if lit:
            out.extend(bytes([len(lit) - 1]) + lit)
            lit.clear()
    while i < len(data):
        n = 1
        while i + n < len(data) and n < 130 and data[i + n] == data[i]:
            n += 1
        if n >= 3:
            flush()
            out += bytes([0x80 | (n - 3), data[i]])
            i += n
        else:
            lit.append(data[i])
            i += 1
            if len(lit) == 128:
                flush()
    flush()
    return bytes(out) + bytes(-len(out) % 4)


def colours(pal: bytes) -> list:
    out = []
    for k in range(16):
        c = int.from_bytes(pal[4 + 2 * k:6 + 2 * k], 'little')
        out.append(((c & 31) * 255 // 31, (c >> 5 & 31) * 255 // 31, (c >> 10 & 31) * 255 // 31))
    return out


def nearest(cols, rgb, allowed):
    return min(allowed, key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], rgb)))


def lum(c):
    return 3 * c[0] + 6 * c[1] + c[2]


def boxes(cols, item):
    """Two pixel_box specs (bgtext.pixel_box) for one banner texture's palette."""
    ink = item.get('erase') or [i for i, c in enumerate(cols) if i and max(c) >= 96 and c[2] * 8 <= max(c)]
    rest = sorted((i for i in range(1, 16) if i not in ink), key=lambda i: lum(cols[i]))
    outline = fill = rest[0]                      # a lighter fill leaves the erased kanji visible as ghosts
    dim = {str(i): nearest(cols, tuple(v * 45 // 100 for v in cols[i]), rest) for i in rest}
    out = []
    for side, box in BOXES.items():
        lines = item[side]
        n = len(lines)
        shown = [k for k, t in enumerate(lines) if t]
        inks = []
        for k in range(n):
            f = shown.index(k) / max(1, len(shown) - 1) if k in shown else 0
            inks.append(nearest(cols, tuple(round(a + (b - a) * f) for a, b in zip(*item.get('grad', (RED, YELLOW)))),
                                ink))
        top = (box[1] + box[3] + 1 - ((n - 1) * LH + 9)) // 2
        out.append({'box': box, 'erase': ink, 'fill': fill, 'outline': outline, 'dim': dim, 'lines': lines,
                    'inks': inks, 'top': top, 'lh': LH})
    return out


def draw(p, k, item):
    """Redraw banner texture k; returns (index buffer before, after, colours) for previews."""
    tex_path, pal_path = BANNERS + (k, 1, 0), BANNERS + (k, 2, 0)
    leaf = pak.read(p, tex_path)
    head, tex = leaf[:12], unrle(leaf[12:])
    assert head[4:8] == bytes.fromhex('0000d02e'), (k, head.hex())
    cols = colours(pak.read(p, pal_path))
    flat = bytearray(v for b in tex for v in (b & 15, b >> 4))
    before = bytes(flat)
    for b in boxes(cols, item):
        bgtext.pixel_box(flat, b, bold=False)
    pak.write(p, tex_path, head + rle(bytes(flat[i] | flat[i + 1] << 4 for i in range(0, len(flat), 2))))
    return before, bytes(flat), cols


def patch(p):
    spec = json.loads(bgtext.SPEC.read_text('utf-8'))['banners']
    for k, item in spec['sets'].items():
        draw(p, int(k), {'right': spec['right'], **item})
