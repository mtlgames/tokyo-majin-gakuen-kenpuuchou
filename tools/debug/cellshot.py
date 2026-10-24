"""Render one NCER cell from the original ROM and from a build, side by side, zoomed.

    .venv/Scripts/python -X utf8 tools/debug/cellshot.py 2/4/2/18 2/4/2/19 2/4/2/20 0 work/qa/cell.png [--zoom 4]
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
import ndspy.rom  # noqa: E402
from PIL import Image  # noqa: E402

import build  # noqa: E402
import nitro  # noqa: E402
import pak  # noqa: E402


def leaf(s):
    return tuple(int(x) for x in s.split('/'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ncer')
    ap.add_argument('ncgr')
    ap.add_argument('nclr')
    ap.add_argument('cell', type=int)
    ap.add_argument('out')
    ap.add_argument('--zoom', type=int, default=4)
    ap.add_argument('--rom', default=str(ROOT / 'build' / 'tmgk-en.nds'))
    a = ap.parse_args()
    _, orig = build.load()
    new = pak.parse(ndspy.rom.NintendoDSRom.fromFile(a.rom).getFileByName('main.pak'))
    ims = []
    for p in (orig, new):
        ncer, ncgr, nclr = (f(pak.read(p, leaf(x))) for f, x in
                            ((nitro.NCER, a.ncer), (nitro.NCGR, a.ncgr), (nitro.NCLR, a.nclr)))
        ims.append(nitro.render_cell(ncer.cells[a.cell], ncer, ncgr, nclr)[0])
    w, h = ims[0].width, ims[0].height
    sheet = Image.new('RGBA', (2 * w + 4, h), (60, 60, 90, 255))
    sheet.alpha_composite(ims[0], (0, 0))
    sheet.alpha_composite(ims[1], (w + 4, 0))
    sheet.resize((sheet.width * a.zoom, sheet.height * a.zoom), Image.NEAREST).save(a.out)
    print(a.out, 'cell bounds', nitro.render_cell(ncer.cells[a.cell], ncer, ncgr, nclr)[1:])


if __name__ == '__main__':
    main()
