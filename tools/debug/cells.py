"""Contact sheet of every cell of every NCER under a PAK folder (original ROM), labelled ncer #cell.

    .venv/Scripts/python -X utf8 tools/debug/cells.py 2/4/16 work/qa/cells_2_4_16.png
Pairs each NCER leaf with the next NCGR and NCLR leaves after it in the folder.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from PIL import Image, ImageDraw  # noqa: E402

import build  # noqa: E402
import nitro  # noqa: E402
import pak  # noqa: E402


def main():
    folder = tuple(int(x) for x in sys.argv[1].split('/'))
    _, p = build.load()
    n = len(pak.entry(p, folder).data.entries)
    kinds = {}
    for i in range(n):
        d = pak.read(p, folder + (i,))
        kinds[i] = d[:4]
    rows = []
    for i in range(n):
        if kinds[i] not in (b'RECN', b'NCER'):
            continue
        g = next((j for j in range(i + 1, n) if kinds[j] in (b'RGCN', b'NCGR')), None)
        c = next((j for j in range(i + 1, n) if kinds[j] in (b'RLCN', b'NCLR')), None)
        if g is None:
            continue
        ncer, ncgr = nitro.NCER(pak.read(p, folder + (i,))), nitro.NCGR(pak.read(p, folder + (g,)))
        nclr = nitro.NCLR(pak.read(p, folder + (c,))) if c is not None else None
        for k, cell in enumerate(ncer.cells):
            try:
                rows.append((f'{i}/{g} #{k}', nitro.render_cell(cell, ncer, ncgr, nclr)[0]))
            except Exception as e:  # noqa: BLE001
                print(i, k, e)
    z = 2
    W = max(im.width for _, im in rows) * z + 120
    H = sum(im.height * z + 4 for _, im in rows)
    sheet = Image.new('RGBA', (W, H), (60, 60, 90, 255))
    dr = ImageDraw.Draw(sheet)
    y = 0
    for name, im in rows:
        dr.text((0, y), name, fill=(255, 255, 0, 255))
        sheet.alpha_composite(im.resize((im.width * z, im.height * z), Image.NEAREST), (120, y))
        y += im.height * z + 4
    sheet.convert('RGB').save(sys.argv[2])
    print(len(rows), 'cells ->', sys.argv[2])


if __name__ == '__main__':
    main()
