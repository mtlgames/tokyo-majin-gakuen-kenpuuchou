"""Destination signboards (PAK 0/7, detour/shop/club bottom screens): vertical red calligraphy on photo art.

Each sign is three 64x64 cells stacked (top, middle, bottom; the bottom one is opaque only to y 25), bright set
NCER 7..39 and the dim copy 43..75, each cell with its own NCGR (n+1) and 16-colour NCLR (n+2). The red ink
(kanji column x 13-47, reading column x 49-62) is erased row by row like redraw.draw (each pixel takes the
nearest non-red pixel in its row), then English capitals are stacked down both columns: the kanji column 2x
bold, the reading column 1x, ink = the palette's brightest red, shadow = its darkest colour.

    .venv/Scripts/python -X utf8 tools/signboards.py OUT.png     # before/after preview of the bright set
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nitro  # noqa: E402
import redraw  # noqa: E402

# (top cell NCER leaf of the bright set, kanji column, reading column); glossary.md names
SIGNS = [(7, 'NEWSPAPER', 'CLUB'),            # 真神学園新聞部 Newspaper Club
         (19, 'ANTIQUES', 'KISARAGI'),        # 如月骨董品店 Kisaragi Antiques
         (31, 'OLD SCHOOL', 'MAGAMI')]        # 真神学園旧校舎 (Magami Academy) Old School Building
DIM = 36                                       # dim copy: same layout 36 leaves on
COLS = {'main': (13, 47, 2, True), 'side': (49, 62, 1, False)}   # x0, x1, scale, bold
Y0, Y1 = 8, 153                                # sign face, canvas y (cell i at y + 64 i)


def reds(colors):
    return {i for i, (r, g, b) in enumerate(colors) if i and r >= 0x40 and r > 2 * g + 0x20}   # dim set reds go down to 4a0808


def letter(ch, s, bold):
    """{(x, y)} of a capital at scale s, caps rows 3-9 of latin.txt -> y 0..7s-1; and its width."""
    rows, cols = redraw._glyph_cols(ch)
    pts = {(i + b, ry - 3) for i, cx in enumerate(cols) for ry in range(3, 10) if rows[ry][cx] == '#'
           for b in range(1 + bold)}
    return {(x * s + dx, y * s + dy) for x, y in pts for dx in range(s) for dy in range(s)}, (len(cols) + bold) * s


def column(text, x0, x1, s, bold):
    h, slots = 7 * s, len(text.replace(' ', '')) + text.count(' ') / 2
    pitch = min(h + 3 * s, (Y1 - Y0 - h) / (slots - 1))
    assert pitch >= h + 1, f'{text!r} does not fit the sign ({pitch:.1f} px pitch)'
    top = Y0 + (Y1 - Y0 + 1 - (h + pitch * (slots - 1))) / 2
    out, y = set(), top
    for ch in text:
        if ch == ' ':
            y += pitch / 2
            continue
        pts, w = letter(ch, s, bold)
        ox = x0 + (x1 - x0 + 1 - w) // 2
        out |= {(ox + x, int(y) + yy) for x, yy in pts}
        y += pitch
    return out


def sign(p, top, main, side):
    import pak
    cells = []
    for i in range(3):
        n = top + 4 * i
        e = nitro.NCER(pak.read(p, (0, 7, n)))
        g = nitro.NCGR(pak.read(p, (0, 7, n + 1)))
        c = nitro.NCLR(pak.read(p, (0, 7, n + 2))).colors[:16]
        cells.append((n, e, g, c, redraw.cell_pixels(e, g, e.cells[0])))
    val, red, opaque, dark = {}, set(), set(), set()
    for i, (n, e, g, c, px) in enumerate(cells):
        R = reds(c)
        for (x, y), (v, _) in px.items():
            val[x, y + 64 * i] = v
            if v:
                opaque.add((x, y + 64 * i))
            if v in R and 12 <= x:
                red.add((x, y + 64 * i))
            if v and sum(c[v]) < 0xA0:
                dark.add((x, y + 64 * i))
    # the ink's dark drop shadow (down-right of it) goes too
    red |= {(x + dx, y + dy) for x, y in red for dx in range(3) for dy in range(3)} & dark
    for (x, y) in sorted(red):
        # not the white frame (index 15, x 63): it smeared white blobs into the board
        keep = [k for k in range(12, 64) if (k, y) in opaque and (k, y) not in red and val[k, y] != 15]
        if keep:
            val[x, y] = val[min(keep, key=lambda k: abs(k - x)), y]
    pts = column(main, *COLS['main']) | column(side, *COLS['side'])
    shade = {(x + 1, y + 1) for x, y in pts} - pts
    assert pts | shade <= opaque, f'{main}/{side}: letters off the sign face'
    for i, (n, e, g, c, px) in enumerate(cells):
        lum = [sum(rgb) if k else 999 for k, rgb in enumerate(c)]
        ink = min(range(1, 16), key=lambda k: (255 - c[k][0]) + c[k][1] + c[k][2])
        dark = min(range(1, 16), key=lambda k: lum[k])
        cv = {(x, y): val[x, y + 64 * i] for (x, y) in px}
        for x, y in shade:
            if 64 * i <= y < 64 * i + 64:
                cv[x, y - 64 * i] = dark
        for x, y in pts:
            if 64 * i <= y < 64 * i + 64:
                cv[x, y - 64 * i] = ink
        redraw.write(g, px, cv, f'sign {n}')
        pak.write(p, (0, 7, n + 1), bytes(g.raw))


def patch(p):
    for top, main, side in SIGNS:
        for t in (top, top + DIM):
            sign(p, t, main, side)


if __name__ == '__main__':
    import build
    from PIL import Image
    _, p = build.load()
    import pak

    def strip(top):
        im = Image.new('RGB', (64, 192))
        for i in range(3):
            n = top + 4 * i
            e = nitro.NCER(pak.read(p, (0, 7, n)))
            img, x0, y0 = nitro.render_cell(e.cells[0], e, nitro.NCGR(pak.read(p, (0, 7, n + 1))),
                                            nitro.NCLR(pak.read(p, (0, 7, n + 2))))
            im.paste(img.convert('RGB'), (x0, 64 * i + y0))
        return im
    olds = [strip(t) for t, _, _ in SIGNS]
    patch(p)
    news = [strip(t) for t, _, _ in SIGNS]
    sheet = Image.new('RGB', (64 * 6 + 20, 192), (40, 40, 60))
    for k, im in enumerate(olds + news):
        sheet.paste(im, (k * 64 + (20 if k >= 3 else 0), 0))
    sheet.resize((sheet.width * 3, sheet.height * 3), Image.NEAREST).save(sys.argv[1])
    print('wrote', sys.argv[1])
