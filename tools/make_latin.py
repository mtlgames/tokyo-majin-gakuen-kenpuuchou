"""One-off: render ASCII glyphs from a TTF into font/latin.txt (stroke pixels only; font.py adds the shadow).
Usage: .venv/Scripts/python tools/make_latin.py C:/Windows/Fonts/tahoma.ttf 11"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CELL_H, BASELINE, MAX_W = 12, 10, 11   # strokes sit above row 10; shadow needs 1 spare column
OUT = Path(__file__).resolve().parent.parent / 'font' / 'latin.txt'


def main(ttf, size):
    f = ImageFont.truetype(ttf, int(size))
    out = ['# =<ascii hex> <advance px>, then 12 rows of stroke pixels (#). Edit freely.']
    for code in range(0x20, 0x7E):
        c = chr(code)
        if c == '\\':
            continue
        img = Image.new('1', (32, CELL_H), 0)
        ImageDraw.Draw(img).text((4, BASELINE), c, font=f, fill=1, anchor='ls')
        px = img.load()
        cols = [x for x in range(32) if any(px[x, y] for y in range(CELL_H))]
        if not cols:
            rows, adv = ['.'] * CELL_H, 4
        else:
            x0, x1 = cols[0], min(cols[-1], cols[0] + MAX_W - 1)
            rows = [''.join('#' if px[x, y] else '.' for x in range(x0, x1 + 1)) for y in range(CELL_H)]
            adv = x1 - x0 + 3          # ink + 1px shadow + 1px gap
        out.append(f'={code:02x} {adv}')
        out += rows
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text('\n'.join(out) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main(*sys.argv[1:3])
