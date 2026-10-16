"""Grayscale contact sheet of every NCGR under a folder (survey aid: read the text, not the colours).
python -X utf8 tools/debug/ncgrsheet.py work/leaves/000/001/001 OUT.png [--cols 16]"""
import argparse
import struct
from pathlib import Path

from PIL import Image, ImageDraw


def ncgr(d):
    """-> (tiles as lists of 64 indices, width in tiles or None, bpp)"""
    assert d[:4] == b'RGCN'
    h, w, bpp = struct.unpack_from('<hhI', d, 0x18)
    bpp = 4 if bpp == 3 else 8
    size = struct.unpack_from('<I', d, 0x28)[0]
    off = 0x18 + struct.unpack_from('<I', d, 0x2C)[0]   # data offset is relative to the RAHC section start
    data = d[off:off + size]
    tb = 32 if bpp == 4 else 64
    tiles = []
    for t in range(len(data) // tb):
        b = data[t * tb:(t + 1) * tb]
        tiles.append([x for byte in b for x in (byte & 15, byte >> 4)] if bpp == 4 else list(b))
    return tiles, (w if w > 0 else None), bpp


def render(tiles, wt, bpp, cols_default):
    wt = wt or cols_default
    rows = (len(tiles) + wt - 1) // wt
    im = Image.new('L', (wt * 8, max(rows, 1) * 8))
    scale = 17 if bpp == 4 else 1
    for i, t in enumerate(tiles):
        x0, y0 = (i % wt) * 8, (i // wt) * 8
        for k, v in enumerate(t):
            im.putpixel((x0 + k % 8, y0 + k // 8), min(255, v * scale))
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('out')
    ap.add_argument('--cols', type=int, default=16)
    ap.add_argument('--maxw', type=int, default=1024)
    a = ap.parse_args()
    items = []
    for p in sorted(Path(a.folder).rglob('*.ncgr')):
        try:
            tiles, wt, bpp = ncgr(p.read_bytes())
        except Exception as e:
            print('skip', p, e)
            continue
        items.append((str(p.relative_to(a.folder)), render(tiles, wt, bpp, a.cols)))
    W = min(a.maxw, max(im.width for _, im in items) if items else 64)
    H = sum(min(im.height, 512) + 12 for _, im in items)
    sheet = Image.new('L', (W, H), 40)
    dr = ImageDraw.Draw(sheet)
    y = 0
    for name, im in items:
        dr.text((0, y), name, fill=255)
        sheet.paste(im.crop((0, 0, min(im.width, W), min(im.height, 512))), (0, y + 12))
        y += min(im.height, 512) + 12
    sheet.save(a.out)
    print(len(items), 'ncgr ->', a.out, sheet.size)


if __name__ == '__main__':
    main()
