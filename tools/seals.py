"""Quiz grade seals (0/19/7, 11, 15 = 不可 可 優): the kanji inside the red brush ring becomes a big F / C / A
(the PS1 port has no such screen; letters chosen as school grades). Inside radius INNER is cleared, the letter
is drawn in Pagella Bold with the ring's most common red."""
import sys
from collections import Counter
from math import hypot
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nitro  # noqa: E402
import pak  # noqa: E402
import redraw  # noqa: E402

FONT = Path(__file__).resolve().parent.parent / 'font' / 'texgyrepagella-bold.otf'
SEALS = {7: 'F', 11: 'C', 15: 'A'}        # NCER leaf in (0, 19) -> letter; NCGR is the next leaf
INNER = 34                                # ring is radius ~33-42; 32-33 left kanji ends touching it


def letter_mask(ch, size=88, height=50):
    im = Image.new('L', (size, size))
    f = ImageFont.truetype(str(FONT), int(height * 1.4))
    x0, y0, x1, y1 = ImageDraw.Draw(im).textbbox((0, 0), ch, font=f)
    ImageDraw.Draw(im).text(((size - (x1 - x0)) / 2 - x0, (size - (y1 - y0)) / 2 - y0), ch, font=f, fill=255)
    return im


def patch(p):
    for e, ch in SEALS.items():
        ncer, ncgr = nitro.NCER(pak.read(p, (0, 19, e))), nitro.NCGR(pak.read(p, (0, 19, e + 1)))
        cell = ncer.cells[0]
        px = redraw.cell_pixels(ncer, ncgr, cell)
        cx = (max(x for x, _ in px) + 1) / 2
        cy = (max(y for _, y in px) + 1) / 2
        ring = Counter(v for (x, y), (v, _) in px.items() if v and 36 <= hypot(x + .5 - cx, y + .5 - cy) <= 39)
        ink = ring.most_common(1)[0][0]
        m = letter_mask(ch)
        val = {}
        for (x, y), (v, _) in px.items():
            inside = hypot(x + .5 - cx, y + .5 - cy) < INNER
            val[x, y] = ink if inside and m.getpixel((x, y)) > 110 else 0 if inside else v
        redraw.write(ncgr, px, val, ch)
        pak.write(p, (0, 19, e + 1), bytes(ncgr.raw))


if __name__ == '__main__':      # python tools/seals.py OUT.png : the three seals after the patch
    import build
    _, p = build.load()
    patch(p)
    ims = []
    for e in SEALS:
        ncer, ncgr = nitro.NCER(pak.read(p, (0, 19, e))), nitro.NCGR(pak.read(p, (0, 19, e + 1)))
        ims.append(nitro.render_cell(ncer.cells[0], ncer, ncgr, nitro.NCLR(pak.read(p, (0, 19, e + 2))))[0])
    s = Image.new('RGBA', (100 * len(ims), 90), (60, 60, 90, 255))
    for i, im in enumerate(ims):
        s.alpha_composite(im, (100 * i, 0))
    s.resize((s.width * 3, s.height * 3), Image.NEAREST).save(sys.argv[1])
