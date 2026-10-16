"""English text drawn into sprite cells (NCER/NCGR in the PAK), using the font/latin.txt letters.

Each REDRAWS row names a cell, the box of one Japanese word in cell coordinates (x0, y0, x1, y1, inclusive),
and the English text. The word's ink is erased (each erased pixel takes the nearest kept pixel in its row, so
stone textures and gradients survive), then the text is drawn in the original's ink colour with its drop shadow at
(+1, +1).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nitro  # noqa: E402

# (ink, shadow, indices to erase): stone panels, form labels (light outline 14 too), tabs
STYLES = {'stone': (1, 15, {1, 15}), 'form': (1, 15, {1, 14, 15}), 'tab': (15, 5, {15, 5})}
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


def text_width(text):
    w = 0
    for ch in text:
        w += SPACE if ch == ' ' else len(_glyph_cols(ch)[1]) + 1
    return w - 1


def text_pixels(text, x, y):
    """{(x, y)} of letter strokes; latin.txt rows are 12 tall with caps on rows 3-9."""
    out = set()
    for ch in text:
        if ch == ' ':
            x += SPACE
            continue
        rows, cols = _glyph_cols(ch)
        for i, cx in enumerate(cols):
            for ry, r in enumerate(rows):
                if r[cx] == '#':
                    out.add((x + i, y + ry))
        x += len(cols) + 1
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
                v = ncgr.raw[a]
                px[k] = (v >> 4 if nib else v & 15) if nib is not None else v, [(a, nib)]
    return px


def draw(ncer, ncgr, cell, box, text, align, style):
    px = cell_pixels(ncer, ncgr, cell)
    x0, y0, x1, y1 = box
    ink, shadow, erase = STYLES[style]
    val = {k: v for k, (v, _) in px.items()}
    old = {(x, y) for (x, y), v in val.items() if x0 <= x <= x1 and y0 <= y <= y1 and v in erase}
    for y in range(y0, y1 + 1):
        keep = [x for x in range(x0, x1 + 1) if (x, y) in val and (x, y) not in old]   # not the frame outside
        for x in range(x0, x1 + 1):
            if (x, y) in old:
                val[x, y] = val[min(keep, key=lambda k: abs(k - x)), y]
    w = text_width(text)
    tx = x0 if align == 'l' else x0 + (x1 - x0 + 1 - w) // 2
    ty = (y0 + y1) // 2 - 6                        # caps (rows 3-9) centred in the box
    pts = text_pixels(text, tx, ty)
    assert all(x0 <= x <= x1 - 1 and y0 <= y <= y1 for x, y in pts), (text, box, w)
    for x, y in pts:
        val[x + 1, y + 1] = shadow
    for p in pts:
        val[p] = ink
    for k, (v, addrs) in px.items():
        if val[k] != v:
            for a, nib in addrs:
                if nib is None:
                    ncgr.raw[a] = val[k]
                else:
                    ncgr.raw[a] = ncgr.raw[a] & (0x0F if nib else 0xF0) | val[k] << (4 if nib else 0)


def _load(p, e, g):
    import pak
    return nitro.NCER(pak.read(p, (1, 1, e))), nitro.NCGR(pak.read(p, (1, 1, g)))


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
