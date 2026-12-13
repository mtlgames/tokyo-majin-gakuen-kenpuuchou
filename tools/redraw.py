"""English text drawn into sprite cells (NCER/NCGR in the PAK), using the font/latin.txt letters.

A redraw names a cell, a box in cell coordinates (x0, y0, x1, y1, inclusive) and the English text. Inside the
box the Japanese ink is erased: each erased pixel takes the nearest kept pixel in its row, so stone textures and
gradients survive, or, with erase "all", every pixel becomes transparent (text-only cells). Then the text is
drawn with the style's ink, optional drop shadow at (+1, +1), optional 1-px outline, optionally bold.

Two sources: REDRAWS below (profile screens, hand-placed boxes) and the screen specs in gfx/*.json:
  {"files": [{"ncer": "000/001/001/001", "ncgr": "000/001/001/002",
              "style": {"ink": 15, "outline": 1, "bold": true, "erase": "all"},
              "cells": {"0": "New Game", "3": [{"box": [x0, y0, x1, y1], "text": "...", "align": "l"}]}}]}
A plain string gets an automatic box: the bounding box of the erasable pixels, text centred on it.
For hand-drawn lettering, style.bitmap is a rectangular list of rows (# = ink, . = transparent),
aligned in the box without scaling or bolding; the usual ink, gradient and shadow still apply.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nitro  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT / 'gfx'

# ink / shadow / outline colour indices; erase = indices to remove, or 'all'
STYLES = {'stone': {'ink': 1, 'shadow': 15, 'erase': {1, 15}},
          'form': {'ink': 1, 'shadow': 15, 'erase': {1, 14, 15}},       # form labels: light outline 14 too
          'tab': {'ink': 15, 'shadow': 5, 'erase': {15, 5}}}
SPACE = 3

# (ncer, ncgr) leaf numbers in PAK (1, 1, n) -> list of (cell, box, text, align, style)
# align: 'l' = start at x0, 'c' = centred in the box.
TAB = (2, 2, 45, 13)
TABS = ['A-Z', 'A-Z', 'A-Z', 'A-Z', 'End', 'Home', 'Month', 'Day', 'Blood']   # 終了 = End, as on the help bar
REDRAWS = {
    # profile form: #2 出身地 [box]; #3 [mm]月 [dd]日生まれ [blood]型 -> [mm] / [dd] Blood [blood]
    (69, 70): [(2, (0, 0, 31, 15), 'Home', 'l', 'form'), (3, (32, 0, 47, 15), '/', 'c', 'form'),
               (3, (80, 0, 127, 15), 'Blood', 'c', 'form'), (3, (160, 0, 176, 15), '', 'l', 'form')],
    (77, 78): [(0, (14, 5, 50, 17), 'Delete', 'l', 'stone'), (0, (62, 5, 98, 17), 'Cancel', 'l', 'stone'),
               (0, (110, 5, 145, 17), 'OK', 'l', 'stone'), (0, (157, 5, 186, 17), 'Tab', 'l', 'stone'),
               (0, (216, 5, 237, 17), 'End', 'l', 'stone')],
    (81, 82): [(0, (14, 5, 50, 17), 'Delete', 'l', 'stone'), (0, (62, 5, 98, 17), 'Cancel', 'l', 'stone'),
               (0, (110, 5, 145, 17), 'OK', 'l', 'stone'), (0, (173, 5, 194, 17), 'End', 'l', 'stone')],
    (85, 86): [(0, (14, 5, 50, 17), 'Cancel', 'l', 'stone'), (0, (62, 5, 98, 17), 'OK', 'l', 'stone'),
               (0, (125, 5, 146, 17), 'End', 'l', 'stone')],
    (89, 90): [(0, (3, 2, 124, 14), 'Is this OK?', 'c', 'stone'), (0, (24, 18, 50, 30), 'Yes', 'c', 'stone'),
               (0, (75, 18, 115, 30), 'No', 'c', 'stone')],
    (99, 100): [(c, TAB, t, 'c', 'tab') for c, t in enumerate(TABS)],
    (103, 104): [(c, TAB, t, 'c', 'tab') for c, t in enumerate(TABS)]
                + [(9, (2, 2, 37, 13), 'Yes', 'c', 'tab'), (10, (2, 2, 37, 13), 'No', 'c', 'tab')],
}
# Profile-entry label (cell 069 #1, 32x16 OBJ at tile unit 5). The ROM copy says NICK; namehack copies the
# label for the current field into OBJ VRAM every frame.
LABEL = (69, 70, 1, (0, 1, 31, 13))
LABELS = {'sur': 'Last', 'giv': 'First', 'nick': 'Nick'}


def _glyph_cols(ch):
    import glyphs
    g = glyphs.LATIN[ch]
    cols = [x for x in range(len(g.rows[0])) if any(r[x] == '#' for r in g.rows)]
    return g.rows, cols


def _bold_x(rows, cols):
    """x of each ink column in bold. A letter with three strokes 1 px apart in some row ("#.#.#": m, w, M, W),
    which doubling would fill solid, is spread 1.5x: m's strokes at 0/3/6 stay apart."""
    if any('#.#.#' in r for r in rows):
        return [int(i * 1.5 + 0.5) for i in range(len(cols))]
    return list(range(len(cols)))


def text_width(text, bold=False):
    w = 0
    for ch in text:
        if ch == ' ':
            w += SPACE
            continue
        rows, cols = _glyph_cols(ch)
        w += (_bold_x(rows, cols)[-1] + 1 if bold else len(cols)) + 1 + bold
    return w - 1


def text_pixels(text, x, y, bold=False):
    """{(x, y)} of letter strokes; latin.txt rows are 12 tall with caps on rows 3-9. Bold doubles each
    stroke one pixel to the right (_bold_x keeps 1-px gaps open)."""
    out = set()
    for ch in text:
        if ch == ' ':
            x += SPACE
            continue
        rows, cols = _glyph_cols(ch)
        xs = _bold_x(rows, cols) if bold else list(range(len(cols)))
        for i, cx in zip(xs, cols):
            for ry, r in enumerate(rows):
                if r[cx] == '#':
                    out.add((x + i, y + ry))
                    if bold:
                        out.add((x + i + 1, y + ry))
        x += (xs[-1] + 1 if bold else len(cols)) + 1 + bold
    return out


def cell_pixels(ncer, ncgr, cell):
    """{(x, y): (value, [(byte, nibble), ...])}: the visible value and every address drawing that pixel."""
    px = {}
    for o in cell:                       # earlier OBJs are on top (render_cell draws them last)
        for (x, y), (a, nib) in nitro.obj_addrs(o, ncer, ncgr).items():
            X = o.w - 1 - x if o.hflip else x
            Y = o.h - 1 - y if o.vflip else y
            k = (o.x + X, o.y + Y)
            if k not in px:
                v = ncgr.raw[a] if a < len(ncgr.raw) else 0
                px[k] = (v >> 4 if nib else v & 15) if nib is not None else v, [(a, nib)]
    return px


TINY = {k: ''.join(rows.split()) for k, rows in {        # 3 columns x 5 rows
    'A': '.#. #.# ### #.# #.#', 'E': '### #.. ##. #.. ###', 'G': '.## #.. #.# #.# .##', 'I': '### .#. .#. .#. ###',
    'N': '##. #.# #.# #.# #.#', 'R': '##. #.# ##. #.# #.#', 'S': '.## #.. .#. ..# ##.', 'T': '### .#. .#. .#. .#.',
    'C': '.## #.. #.. #.. .##', 'F': '### #.. ##. #.. #..', 'L': '#.. #.. #.. #.. ###', 'O': '.#. #.# #.# #.# .#.',
    'Y': '#.# #.# .#. .#. .#.', '+': '... .#. ### .#. ...', '-': '... ... ### ... ...',
}.items()}


def tiny_pixels(text, box, vertical):
    """3x5 capitals with 1-px gaps, centred in the box; vertical stacks the letters top to bottom; '\\n' = rows."""
    x0, y0, x1, y1 = box
    if '\n' in text:                               # each row centred, 2-px gap, the block centred in the box
        rows = text.split('\n')
        top = y0 + (y1 - y0 + 1 - (7 * len(rows) - 2)) // 2
        return set().union(*(tiny_pixels(r, (x0, top + 7 * i, x1, top + 7 * i + 4), False)
                             for i, r in enumerate(rows)))
    n = len(text)
    w, h = (3, 6 * n - 1) if vertical else (4 * n - 1, 5)
    ox, oy = x0 + (x1 - x0 + 1 - w) // 2, y0 + (y1 - y0 + 1 - h) // 2
    pts = set()
    for i, ch in enumerate(text.upper()):
        dx, dy = (0, 6 * i) if vertical else (4 * i, 0)
        pts |= {(ox + dx + k % 3, oy + dy + k // 3) for k, c in enumerate(TINY[ch]) if c == '#'}
    return pts


def bitmap_pixels(rows, box, align):
    """Place a hand-drawn ink mask at native resolution; reserve decoration space in the box's bounds."""
    w, h = len(rows[0]), len(rows)
    assert w and all(len(row) == w and set(row) <= {'.', '#'} for row in rows), 'invalid bitmap rows'
    x0, y0, x1, y1 = box
    assert w <= x1 - x0 + 1 and h <= y1 - y0 + 1, 'bitmap exceeds its box'
    ox = x0 if align == 'l' else x1 + 1 - w if align == 'r' else x0 + (x1 - x0 + 1 - w) // 2
    oy = y0 + (y1 - y0 + 1 - h) // 2
    return {(ox + x, oy + y) for y, row in enumerate(rows) for x, pixel in enumerate(row) if pixel == '#'}


def erasable(px, style, box=None):
    erase = style['erase']
    return {k for k, (v, _) in px.items() if v and (erase == 'all' or v in erase)
            and (box is None or box[0] <= k[0] <= box[2] and box[1] <= k[1] <= box[3])}


def draw(ncer, ncgr, cell, box, text, align, style):
    style = STYLES[style] if isinstance(style, str) else style
    px = cell_pixels(ncer, ncgr, cell)
    x0, y0, x1, y1 = box
    val = {k: v for k, (v, _) in px.items()}
    old = set() if style.get('fill') is not None else erasable(px, style, box)
    for y in range(y0, y1 + 1):
        keep = [x for x in range(x0, x1 + 1) if (x, y) in val and (x, y) not in old]   # not the frame outside
        for x in range(x0, x1 + 1):
            if (x, y) in old:
                val[x, y] = 0 if style['erase'] == 'all' else val[min(keep, key=lambda k: abs(k - x)), y]
    if style.get('fill') is not None:              # lettering painted into art: cover the box with one colour
        for x, y in val:
            if x0 <= x <= x1 and y0 <= y <= y1:
                val[x, y] = style['fill']
    bold = style.get('bold', False)
    w = None
    if style.get('bitmap'):                        # hand-drawn display lettering, no font rasterisation
        pts = bitmap_pixels(style['bitmap'], box, align)
    elif style.get('tiny'):                        # 3x5 caps for label slots too small for the font
        pts = tiny_pixels(text, box, style.get('vertical', False))
    else:
        w = text_width(text, bold)
        tx = x0 if align == 'l' else x1 + 1 - w if align == 'r' else x0 + (x1 - x0 + 1 - w) // 2
        ty = (y0 + y1) // 2 - 6                    # caps (rows 3-9) centred in the box
        pts = text_pixels(text, tx, ty, bold)
    deco = set()
    if style.get('outline') is not None:
        deco = {(x + dx, y + dy) for x, y in pts for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - pts
        for p in deco:
            val[p] = style['outline']
    if style.get('shadow') is not None:
        shade = {(x + 1, y + 1) for x, y in pts} - pts - deco
        deco |= shade
        for p in shade:
            val[p] = style['shadow']
    ink = style['ink']                             # a list = gradient, top row to bottom row
    ys = [y for _, y in pts] or [0]
    for p in pts:
        val[p] = ink[(p[1] - min(ys)) * len(ink) // (max(ys) - min(ys) + 1)] if isinstance(ink, list) else ink
    outside = [p for p in pts | deco if p not in px]
    assert not outside, f'{text!r} does not fit box {box} (width {w}): {outside[:3]}'
    write(ncgr, px, val, text)


def write(ncgr, px, val, what=''):
    """Store the new pixel values val {(x, y): v} through every address cell_pixels found for them."""
    written = {}
    for k, (v, addrs) in px.items():
        if val[k] != v:
            for a, nib in addrs:
                assert written.setdefault((a, nib), val[k]) == val[k], f'{what!r}: tile shared within the cell'
                if nib is None:
                    ncgr.raw[a] = val[k]
                else:
                    ncgr.raw[a] = ncgr.raw[a] & (0x0F if nib else 0xF0) | val[k] << (4 if nib else 0)


def auto_box(ncer, ncgr, cell, style):
    """Bounding box of the erasable pixels (the Japanese text), 1 px wider for its shadow/outline."""
    pts = erasable(cell_pixels(ncer, ncgr, cell), style)
    assert pts, 'nothing to erase'
    return (min(x for x, _ in pts), min(y for _, y in pts), max(x for x, _ in pts), max(y for _, y in pts))


def _load(p, e, g):
    import pak
    return nitro.NCER(pak.read(p, (1, 1, e))), nitro.NCGR(pak.read(p, (1, 1, g)))


def _path(leaf: str) -> tuple:
    return tuple(int(x) for x in leaf.split('/'))


def widen(p, f):
    """f['widen'] = {"cells": [...], "x": 40, "wide": {"cell": maxX}}: each cell's 16x16 OBJ at x becomes 32x16 on
    8 blank tiles appended to the NCGR (it has no spare tiles), and the cell's bounds (maxX, radius) grow to match.
    A "wide" cell gets a 64x32 OBJ (32 tiles; no 16-tall shape is wider than 32) and the given maxX. For 16-px
    name slots."""
    import struct
    import pak
    w = f['widen']
    d, g = bytearray(pak.read(p, _path(f['ncer']))), bytearray(pak.read(p, _path(f['ncgr'])))
    ncer = nitro.NCER(bytes(d))
    ncgr = nitro.NCGR(bytes(g))
    assert ncgr.bpp == 4 and not ncgr.linear and ncer.mapping in (1, 2, 3), 'widen: 1D 4bpp tiles only'
    unit = ncer.tile_unit(4)
    base, es, oam = _ncer_table(d)
    assert es == 16, 'widen: no cell bounds'
    for c in w['cells']:
        cnt, attr, off = struct.unpack_from('<HHI', d, base + c * es)
        ks = [k for k, o in enumerate(ncer.cells[c]) if (o.x, o.w, o.h) == (w['x'], 16, 16)]
        assert len(ks) == 1, f'widen: cell {c} has no single 16x16 OBJ at x {w["x"]}'
        a = oam + off + 6 * ks[0]
        a0, a1, a2 = struct.unpack_from('<HHH', d, a)
        n = (len(g) - ncgr.off) // 32                    # tiles now; new ones go at the end
        assert n % unit == 0
        big = str(c) in w.get('wide', {})
        g += bytes((32 if big else 8) * 32)
        a0, a1 = (a0 & 0x3FFF) | 1 << 14, (a1 & 0x3FFF) | (3 if big else 2) << 14   # horizontal: 64x32 / 32x16
        struct.pack_into('<HHH', d, a, a0, a1, (a2 & ~0x3FF) | n // unit)
        maxx = w['wide'][str(c)] if big else w['x'] + 31
        mx, _ = struct.unpack_from('<hh', d, base + c * es + 8)
        assert attr & 0xFF == (mx + 5) // 4, f'widen: cell {c} radius rule'   # seen: maxX 55/63/71/79 -> 15/17/19/21
        struct.pack_into('<HHI', d, base + c * es, cnt, (attr & ~0xFF) | (maxx + 5) // 4, off)
        struct.pack_into('<h', d, base + c * es + 8, max(mx, maxx))
    size = len(g) - ncgr.off
    struct.pack_into('<I', g, 0x08, len(g))
    struct.pack_into('<I', g, 0x14, len(g) - 0x10)
    struct.pack_into('<I', g, 0x28, size)
    pak.write(p, _path(f['ncer']), bytes(d))
    pak.write(p, _path(f['ncgr']), bytes(g))


def grow(p, f):
    """f['grow'] = {"cell": [x0, x1]}: the cell's OBJs cover columns x0..x1 (inclusive, a multiple of 16 wide):
    32x16 and 16x16 OBJs on the 16-px grid from x0 stay, 8-wide ones in the span are dropped and each gap gets a
    new 16x16 OBJ on blank tiles appended to the NCGR (pack() later moves them into freed tiles). The cell's OAMs
    are rewritten at the end of the OAM table (CEBK grows; the LBAL/UEXT sections after it move). For staff-roll
    names wider than the Japanese ones."""
    import math
    import struct
    import pak
    d, g = bytearray(pak.read(p, _path(f['ncer']))), bytearray(pak.read(p, _path(f['ncgr'])))
    ncer = nitro.NCER(bytes(d))
    ncgr = nitro.NCGR(bytes(g))
    assert ncgr.bpp == 4 and not ncgr.linear and ncer.mapping in (1, 2, 3), 'grow: 1D 4bpp tiles only'
    unit = ncer.tile_unit(4)
    base, es, oam = _ncer_table(d)
    assert es == 16, 'grow: no cell bounds'
    end = 0x10 + struct.unpack_from('<I', d, 0x14)[0]          # CEBK end: new OAM runs go here
    add = bytearray()
    for c, (x0, x1) in f['grow'].items():
        c = int(c)
        assert (x1 + 1 - x0) % 16 == 0, f'grow: cell {c} span not 16-px slots'
        cnt, attr, off = struct.unpack_from('<HHI', d, base + c * es)
        raw = [struct.unpack_from('<HHH', d, oam + off + 6 * k) for k in range(cnt)]
        objs = list(zip(ncer.cells[c], raw))
        inside = [(o, r) for o, r in objs if x0 <= o.x <= x1]
        assert inside and all(o.x + o.w - 1 <= x1 and o.h == 16 and o.y == inside[0][0].y for o, _ in inside), \
            f'grow: cell {c} OBJs do not fit the span'
        keep = [(o, r) for o, r in objs if not x0 <= o.x <= x1 or (o.w in (16, 32) and (o.x - x0) % 16 == 0)]
        a0, a1, a2 = inside[0][1]
        n = (len(g) - ncgr.off) // 32
        assert n % unit == 0 and 4 % unit == 0
        new = []
        for x in range(x0, x1 + 1, 16):
            if not any(o.x <= x < o.x + o.w for o, _ in keep):
                new.append(((a0 & 0x3FFF), (a1 & 0x3E00) | 1 << 14 | x & 0x1FF, (a2 & ~0x3FF) | n // unit))
                g += bytes(4 * 32)                       # square shape, size 1 = 16x16: 4 blank tiles
                n += 4
        run = [r for _, r in keep] + new
        mx, my, nx, ny = struct.unpack_from('<hhhh', d, base + c * es + 8)
        mx, nx = max(mx, x1), min(nx, x0)
        r = math.ceil(math.hypot(max(abs(mx), abs(nx)), max(abs(my), abs(ny))) / 4) & 63   # as most original cells
        struct.pack_into('<HHIhhhh', d, base + c * es, len(run), (attr & ~63) | r, end - oam + len(add),
                         mx, my, nx, ny)
        add += b''.join(struct.pack('<HHH', *t) for t in run)
    add += bytes(-len(add) % 4)
    d[end:end] = add
    struct.pack_into('<I', d, 0x14, end - 0x10 + len(add))
    struct.pack_into('<I', d, 0x08, len(d))
    size = len(g) - ncgr.off
    struct.pack_into('<I', g, 0x08, len(g))
    struct.pack_into('<I', g, 0x14, len(g) - 0x10)
    struct.pack_into('<I', g, 0x28, size)
    pak.write(p, _path(f['ncer']), bytes(d))
    pak.write(p, _path(f['ncgr']), bytes(g))


def pack(p, f, n0):
    """After drawing a grown file: drop OBJs left blank, move the OBJs on appended tiles (index >= n0) into tile
    units no OBJ uses any more, and cut the NCGR back to n0 tiles. The NCGR must not grow: the staff roll loads its
    three NCGRs one after another into an OBJ VRAM ring, and a bigger one put the next file on top of the previous
    one's tiles while both were on screen (garbled names, seen in game 2026-12-13)."""
    import struct
    import pak
    d, g = bytearray(pak.read(p, _path(f['ncer']))), bytearray(pak.read(p, _path(f['ncgr'])))
    ncer = nitro.NCER(bytes(d))
    ncgr = nitro.NCGR(bytes(g))
    unit = ncer.tile_unit(4)
    base, es, oam = _ncer_table(d)
    units = lambda o: range(o.tile, o.tile + -(-o.w * o.h // 64 // unit))   # noqa: E731
    runs = []
    for c, cell in enumerate(ncer.cells):
        cnt, _, off = struct.unpack_from('<HHI', d, base + c * es)
        raw = [list(struct.unpack_from('<HHH', d, oam + off + 6 * k)) for k in range(cnt)]
        runs.append((off, [(o, r) for o, r in zip(cell, raw) if any(nitro.obj_pixels(o, ncer, ncgr).values())]))
    used = {u for _, run in runs for o, _ in run for u in units(o)}
    free = [u for u in range(n0 // unit) if u not in used]
    for _, run in runs:
        for o, r in run:
            if o.tile * unit >= n0:
                k = len(units(o))
                i = next((i for i in range(len(free) - k + 1) if free[i + k - 1] - free[i] == k - 1), None)
                assert i is not None, f"{f['ncgr']}: no free tiles for a grown OBJ, the NCGR would grow"
                u, free[i:i + k] = free[i], []
                a, b, size = ncgr.off + o.tile * unit * 32, ncgr.off + u * unit * 32, k * unit * 32
                g[b:b + size] = g[a:a + size]
                r[2] = (r[2] & ~0x3FF) | u
    for c, (off, run) in enumerate(runs):
        struct.pack_into('<H', d, base + c * es, len(run))
        for k, (_, r) in enumerate(run):
            struct.pack_into('<HHH', d, oam + off + 6 * k, *r)
    del g[ncgr.off + n0 * 32:]
    struct.pack_into('<I', g, 0x08, len(g))
    struct.pack_into('<I', g, 0x14, len(g) - 0x10)
    struct.pack_into('<I', g, 0x28, n0 * 32)
    pak.write(p, _path(f['ncer']), bytes(d))
    pak.write(p, _path(f['ncgr']), bytes(g))


def apply_spec(p, spec: dict):
    import pak
    for f in spec['files']:
        if 'widen' in f:
            widen(p, f)
        if 'grow' in f:
            n0 = (len(pak.read(p, _path(f['ncgr']))) - nitro.NCGR(pak.read(p, _path(f['ncgr']))).off) // 32
            grow(p, f)
        ncer = nitro.NCER(pak.read(p, _path(f['ncer'])))
        old = pak.read(p, _path(f['ncgr']))
        targets = [_path(f['ncgr'])]
        # twin copy of the same image just before the NCER (same size, header byte 0x24 = 1, other tile order):
        # some screens load that one (Oboro yin-yang words 0/13/21 vs 0/13/23), so it is redrawn too
        twin = _path(f['ncer'])[:-1] + (_path(f['ncer'])[-1] - 1,)
        try:
            t = pak.read(p, twin)
        except (IndexError, KeyError, ValueError):
            t = b''
        if twin not in targets and t[:4] == b'RGCN' and len(t) == len(old) and t[0x24] == 1 and old[0x24] == 0:
            targets.append(twin)
        for g in targets:
            ncgr = nitro.NCGR(pak.read(p, g))
            for c, rows in f['cells'].items():
                cell = ncer.cells[int(c)]
                if isinstance(rows, str):
                    style = _style(f['style'])
                    rows = [{'box': auto_box(ncer, ncgr, cell, style), 'text': rows}]
                for r in rows:
                    style = _style({**f['style'], **r.get('style', {})})
                    try:
                        draw(ncer, ncgr, cell, tuple(r['box']), r['text'], r.get('align', 'c'), style)
                    except AssertionError as ex:
                        raise AssertionError(f"{f['ncer']} #{c}: {ex}") from None
            pak.write(p, g, bytes(ncgr.raw))
        if 'grow' in f:
            assert targets == [_path(f['ncgr'])], 'grow: twin NCGR not handled'
            pack(p, f, n0)
        if 'swap' in f or 'move' in f:      # 第 N ターン -> Turn N: "Turn" into 第's cell, digits moved right
            d = pak.read(p, _path(f['ncer']))
            if 'swap' in f:
                a, b, dx = f['swap']
                d = move_cells(swap_cells(d, a, b), [a], dx)
            if 'move' in f:
                d = move_cells(d, f['move']['cells'], f['move']['dx'])
            pak.write(p, _path(f['ncer']), d)


def _ncer_table(d):
    import struct
    n, bank, toff = struct.unpack_from('<HHI', d, 0x18)
    base, es = 0x18 + toff, (16 if bank == 1 else 8)
    return base, es, base + n * es


def swap_cells(d: bytes, a: int, b: int) -> bytes:
    """Swap the table entries of NCER cells a and b: the game draws b's art where it drew a."""
    d = bytearray(d)
    base, es, _ = _ncer_table(d)
    ea, eb = base + a * es, base + b * es
    d[ea:ea + es], d[eb:eb + es] = d[eb:eb + es], d[ea:ea + es]
    return bytes(d)


def move_cells(d: bytes, cells, dx: int) -> bytes:
    """Shift every OAM of the given cells by dx px (cells sharing OAMs would move twice: not checked)."""
    import struct
    d = bytearray(d)
    base, es, oam = _ncer_table(d)
    for c in cells:
        cnt, _, off = struct.unpack_from('<HHI', d, base + c * es)
        for k in range(cnt):
            o = oam + off + 6 * k + 2
            a1 = struct.unpack_from('<H', d, o)[0]
            struct.pack_into('<H', d, o, (a1 & ~0x1FF) | ((a1 + dx) & 0x1FF))
    return bytes(d)


def _style(s: dict) -> dict:
    s = dict(s)
    if s.get('erase') != 'all':
        s['erase'] = set(s.get('erase') or {s['ink']} | ({s['shadow']} if s.get('shadow') is not None else set()))
    return s


def label_tiles(p) -> dict:
    """{'sur'|'giv'|'nick': the label OBJ's tile bytes} as they sit in OBJ VRAM."""
    e, g, c, box = LABEL
    out = {}
    for k, text in LABELS.items():
        ncer, ncgr = _load(p, e, g)
        o = next(o for o in ncer.cells[c] if (o.w, o.h) == (32, 16))
        draw(ncer, ncgr, ncer.cells[c], box, text, 'l', 'stone')
        a = ncgr.off + o.tile * ncer.tile_unit(ncgr.bpp) * ncgr.tb
        out[k] = bytes(ncgr.raw[a:a + o.w * o.h // 2])
    return out


def patch_pak(p):
    import pak
    for (e, g), rows in REDRAWS.items():
        ncer, ncgr = _load(p, e, g)
        for c, box, text, align, style in rows:
            draw(ncer, ncgr, ncer.cells[c], box, text, align, style)
        pak.write(p, (1, 1, g), bytes(ncgr.raw))
    e, g, c, box = LABEL
    ncer, ncgr = _load(p, e, g)
    draw(ncer, ncgr, ncer.cells[c], box, LABELS['nick'], 'l', 'stone')
    pak.write(p, (1, 1, g), bytes(ncgr.raw))
    for f in sorted(SPECS.glob('*.json')):
        apply_spec(p, json.loads(f.read_text('utf-8')))


def preview(spec_file: str, out: str, zoom: int = 3):
    """Render every cell a spec touches, before (left) and after (right), into one PNG."""
    import build
    import pak
    from PIL import Image, ImageDraw
    spec = json.loads(Path(spec_file).read_text('utf-8'))
    _, p = build.load()
    before = {}
    for f in spec['files']:
        before[f['ncer']] = (nitro.NCER(pak.read(p, _path(f['ncer']))), nitro.NCGR(pak.read(p, _path(f['ncgr']))))
    apply_spec(p, spec)
    rows = []
    for f in spec['files']:
        nclr = nitro.NCLR(pak.read(p, _path(f['nclr']))) if f.get('nclr') else None
        ncer, ncgr0 = before[f['ncer']]
        ncer1 = nitro.NCER(pak.read(p, _path(f['ncer'])))     # widen changes OBJs
        ncgr1 = nitro.NCGR(pak.read(p, _path(f['ncgr'])))
        for c in range(len(ncer.cells)):           # every cell: shared tiles can change cells not in the spec
            a = nitro.render_cell(ncer.cells[c], ncer, ncgr0, nclr)[0]
            b = nitro.render_cell(ncer1.cells[c], ncer1, ncgr1, nclr)[0]
            mark = '' if str(c) in f['cells'] else '  (not in spec: must be unchanged)'
            rows.append((f"{f['ncer']} #{c}{mark}", a, b))
    W = max(a.width for _, a, _ in rows) * zoom
    H = sum(a.height * zoom + 14 for _, a, _ in rows)
    sheet = Image.new('RGBA', (2 * W + 12, H), (60, 60, 90, 255))
    dr = ImageDraw.Draw(sheet)
    y = 0
    for name, a, b in rows:
        dr.text((0, y), name, fill=(255, 255, 0, 255))
        sheet.alpha_composite(a.resize((a.width * zoom, a.height * zoom), Image.NEAREST), (0, y + 12))
        sheet.alpha_composite(b.resize((b.width * zoom, b.height * zoom), Image.NEAREST), (W + 12, y + 12))
        y += a.height * zoom + 14
    sheet.convert('RGB').save(out)
    print(len(rows), 'cells ->', out)


if __name__ == '__main__':
    # python tools/redraw.py gfx/title.json OUT.png : before/after sheet of one spec
    preview(sys.argv[1], sys.argv[2])
