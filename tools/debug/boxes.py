"""Pages of dialogue-box crops from a warp run, for reading every box at full size.

    .venv/Scripts/python -X utf8 tools/debug/boxes.py work/qa/warp/s002-0300 [--out DIR] [--per 24]

Crops the text box (top screen y 144-190) and the caption column (x 216-256) out of every
f<frame>.png, drops repeats, and writes <out>/<name>-NN.png pages, two columns of crops each.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

BOX = (0, 144, 256, 190)
CAP = (216, 0, 256, 192)


def crops(run: Path):
    last = None
    for f in sorted(run.glob('f*.png')):
        im = Image.open(f).convert('RGB')
        box = im.crop(BOX)
        if last is None or ImageChops.difference(box, last).getbbox():
            yield f.stem, box, im.crop(CAP)
            last = box


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run', type=Path)
    ap.add_argument('--out', type=Path)
    ap.add_argument('--per', type=int, default=24)
    a = ap.parse_args()
    out = a.out or a.run / 'boxes'
    out.mkdir(parents=True, exist_ok=True)
    tiles = list(crops(a.run))
    w, h = BOX[2] + 40 + 4, BOX[3] - BOX[1] + 12
    for n in range(0, len(tiles), a.per):
        page = tiles[n:n + a.per]
        rows = (len(page) + 1) // 2
        sheet = Image.new('RGB', (2 * w, rows * h), (60, 0, 60))
        d = ImageDraw.Draw(sheet)
        for k, (name, box, cap) in enumerate(page):
            x, y = (k % 2) * w, (k // 2) * h
            d.text((x + 2, y), name, fill=(255, 255, 0))
            sheet.paste(box, (x, y + 11))
            sheet.paste(cap.resize((40, 46)), (x + 258, y + 11))   # caption column, squashed: presence only
        sheet.save(out / f'{a.run.name}-{n // a.per:02d}.png')
    print(f'{len(tiles)} boxes -> {out}')


if __name__ == '__main__':
    main()
