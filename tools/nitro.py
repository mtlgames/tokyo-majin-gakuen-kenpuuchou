"""Nitro 2D graphics: NCGR tiles, NCLR palettes, NCER cells (sprites built from OAM entries).
Read side for the graphics survey; write side (tile re-encode in place) for redraws.

NCGR 'RGCN' + 'RAHC' @0x10: h, w (tiles; -1 = 1D sprite data), bpp (3 = 4bpp, 4 = 8bpp), mapping, linear @0x24, size @0x28,
     data offset @0x2C (relative to 0x18).
NCLR 'RLCN' + 'TTLP' @0x10: bpp @0x18, size @0x20, data offset @0x24 (relative to 0x18): BGR555 colours.
NCER 'RECN' + 'KBEC' @0x10: cells @0x18, bank type @0x1A (1 = 16-byte cell entries with a bounding box),
     cell table offset @0x1C (relative to 0x18), mapping mode @0x20 (0..3 = 1D 32/64/128/256 KB, 4 = 2D;
     1D tile number unit = 32 << mode bytes). OAM entries (6 bytes) follow the cell table.
"""
import struct

SHAPES = {(0, 0): (8, 8), (0, 1): (16, 16), (0, 2): (32, 32), (0, 3): (64, 64),
          (1, 0): (16, 8), (1, 1): (32, 8), (1, 2): (32, 16), (1, 3): (64, 32),
          (2, 0): (8, 16), (2, 1): (8, 32), (2, 2): (16, 32), (2, 3): (32, 64)}


class NCGR:
    def __init__(self, d):
        assert d[:4] == b'RGCN', d[:4]
        self.raw = bytearray(d)
        self.h, self.w, bpp, self.mapping = struct.unpack_from('<hhII', d, 0x18)
        self.bpp = 4 if bpp == 3 else 8
        self.size = struct.unpack_from('<I', d, 0x28)[0]
        self.off = 0x18 + struct.unpack_from('<I', d, 0x2C)[0]
        self.tb = 32 if self.bpp == 4 else 64
        self.linear = struct.unpack_from('<I', d, 0x24)[0] == 1

    def tile(self, n):
        b = self.raw[self.off + n * self.tb:self.off + (n + 1) * self.tb]
        if len(b) < self.tb:
            return [0] * 64
        return [x for v in b for x in (v & 15, v >> 4)] if self.bpp == 4 else list(b)

    def set_tile(self, n, px):
        if self.bpp == 4:
            b = bytes(px[i] | px[i + 1] << 4 for i in range(0, 64, 2))
        else:
            b = bytes(px)
        self.raw[self.off + n * self.tb:self.off + (n + 1) * self.tb] = b


class NCLR:
    def __init__(self, d):
        assert d[:4] == b'RLCN', d[:4]
        size = struct.unpack_from('<I', d, 0x20)[0]
        off = 0x18 + struct.unpack_from('<I', d, 0x24)[0]
        self.colors = []
        for i in range(size // 2):
            v = struct.unpack_from('<H', d, off + 2 * i)[0]
            self.colors.append(((v & 31) * 255 // 31, (v >> 5 & 31) * 255 // 31, (v >> 10 & 31) * 255 // 31))


class OAM:
    def __init__(self, a0, a1, a2):
        self.y = a0 & 0xFF
        self.y = self.y - 256 if self.y >= 128 else self.y
        self.x = a1 & 0x1FF
        self.x = self.x - 512 if self.x >= 256 else self.x
        self.w, self.h = SHAPES[(a0 >> 14, a1 >> 14)]
        self.bpp8 = bool(a0 & 0x2000)
        self.hflip, self.vflip = bool(a1 & 0x1000), bool(a1 & 0x2000)
        self.tile, self.pal = a2 & 0x3FF, a2 >> 12


class NCER:
    def __init__(self, d):
        assert d[:4] == b'RECN', d[:4]
        n, bank, toff, self.mapping = struct.unpack_from('<HHII', d, 0x18)
        base = 0x18 + toff
        es = 16 if bank == 1 else 8
        oam_base = base + n * es
        self.cells = []
        for i in range(n):
            cnt, attr, ooff = struct.unpack_from('<HHI', d, base + i * es)
            objs = [OAM(*struct.unpack_from('<HHH', d, oam_base + ooff + 6 * k)) for k in range(cnt)]
            self.cells.append(objs)

    def tile_unit(self, bpp):
        """tile-number unit in tiles of this bpp"""
        if self.mapping == 4:
            return 1
        return max(1, (32 << self.mapping) // (32 if bpp == 4 else 64))


def obj_addrs(o, ncer, ncgr, w2d=32):
    """{(x, y): (byte offset in ncgr.raw, nibble or None)} for every pixel of one OBJ, unflipped.
    The tile data decides the bpp (OAM flags in some NCERs disagree). 1D tiled: the OBJ's tiles are
    consecutive, row-major; 1D linear (NCGR 0x24 == 1): the OBJ is one row-major bitmap; 2D: 32-tile-wide sheet."""
    bpp = ncgr.bpp
    start = ncgr.off + o.tile * ncer.tile_unit(bpp) * ncgr.tb
    out = {}
    for y in range(o.h):
        for x in range(o.w):
            if ncer.mapping == 4:
                t = (y // 8) * w2d + (x // 8) * (2 if bpp == 8 else 1)
                k = (y % 8) * 8 + x % 8
                a = ncgr.off + o.tile * 32 + t * 32
            elif ncgr.linear:
                t, k, a = 0, y * o.w + x, start
            else:
                t = (y // 8) * (o.w // 8) + x // 8
                k = (y % 8) * 8 + x % 8
                a = start + t * ncgr.tb
            out[x, y] = (a + k, None) if bpp == 8 else (a + k // 2, k & 1)
    return out


def obj_pixels(o, ncer, ncgr):
    """{(x, y): colour index} for one OBJ as drawn (flips applied)."""
    out = {}
    for (x, y), (a, nib) in obj_addrs(o, ncer, ncgr).items():
        v = ncgr.raw[a] if a < len(ncgr.raw) else 0
        if nib is not None:
            v = v >> 4 if nib else v & 15
        X = o.w - 1 - x if o.hflip else x
        Y = o.h - 1 - y if o.vflip else y
        out[X, Y] = v
    return out


def render_cell(cell, ncer, ncgr, nclr=None):
    """-> (PIL RGBA image, x0, y0) with the cell drawn as the hardware would (no rotation/scaling)."""
    from PIL import Image
    if not cell:
        return Image.new('RGBA', (8, 8)), 0, 0
    x0 = min(o.x for o in cell)
    y0 = min(o.y for o in cell)
    x1 = max(o.x + o.w for o in cell)
    y1 = max(o.y + o.h for o in cell)
    im = Image.new('RGBA', (x1 - x0, y1 - y0))
    for o in reversed(cell):
        for (X, Y), v in obj_pixels(o, ncer, ncgr).items():
            if not v:
                continue
            i = o.pal * 16 + v if ncgr.bpp == 4 else v
            if nclr:
                c = nclr.colors[i] if i < len(nclr.colors) else (255, 0, 255)
            else:
                c = (v * 17,) * 3 if ncgr.bpp == 4 else (v,) * 3
            im.putpixel((o.x - x0 + X, o.y - y0 + Y), c + (255,))
    return im, x0, y0
