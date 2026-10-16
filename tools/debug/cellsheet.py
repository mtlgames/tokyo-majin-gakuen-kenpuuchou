"""Contact sheet of every NCER cell under a folder, drawn with its sibling NCGR/NCLR (same folder, next files).
python -X utf8 tools/debug/cellsheet.py work/leaves/000/001/001 OUT.png [--zoom 2]"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import nitro  # noqa: E402


def _fit(ncer_path, ncgr_path):
    """How well an NCGR fits an NCER: tiles left over past the highest tile any OBJ reads (None = too small)."""
    try:
        e, g = nitro.NCER(ncer_path.read_bytes()), nitro.NCGR(ncgr_path.read_bytes())
    except Exception:
        return None
    need = 0
    for cell in e.cells:
        for o in cell:
            n = o.tile * e.tile_unit(g.bpp) + (o.w * o.h * g.bpp // 8) // g.tb
            need = max(need, n)
    have = g.size // g.tb
    return have - need if have >= need else None


def sets(folder):
    """(ncer, ncgr, nclr) triples. Groups come as ncer,ncgr,nclr or ncgr,ncer,nclr: each NCER takes the NCGR
    right after it, else the one right before it, else the neighbour (within 2 files) that fits its tiles."""
    for d in sorted({p.parent for p in Path(folder).rglob('*.ncer')}):
        files = sorted(d.iterdir())
        for i, p in enumerate(files):
            if p.suffix != '.ncer':
                continue
            adj = [q for q in (files[i + 1] if i + 1 < len(files) else None, files[i - 1] if i else None)
                   if q is not None and q.suffix == '.ncgr' and _fit(p, q) is not None]
            near = [q for q in files[max(0, i - 2):i + 3] if q.suffix == '.ncgr']
            fits = [(f, q) for q in near if (f := _fit(p, q)) is not None]
            g = adj[0] if adj else min(fits, key=lambda t: t[0])[1] if fits else (near[0] if near else None)
            c = next((q for q in files[i + 1:i + 4] if q.suffix == '.nclr'), None)
            if g:
                yield p, g, c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('out')
    ap.add_argument('--zoom', type=int, default=2)
    ap.add_argument('--width', type=int, default=1200)
    a = ap.parse_args()
    tiles = []
    for e, g, c in sets(a.folder):
        try:
            ncer, ncgr = nitro.NCER(e.read_bytes()), nitro.NCGR(g.read_bytes())
            nclr = nitro.NCLR(c.read_bytes()) if c else None
        except Exception as ex:
            print('skip', e, ex)
            continue
        for k, cell in enumerate(ncer.cells):
            try:
                im, _, _ = nitro.render_cell(cell, ncer, ncgr, nclr)
            except Exception as ex:
                print('cell fail', e, k, ex)
                continue
            tiles.append((f'{e.relative_to(a.folder)}#{k}', im))
    if not tiles:
        print('no cells')
        return
    Z = a.zoom
    x = y = rowh = 0
    pos = []
    for name, im in tiles:
        w, h = max(im.width * Z, 90), im.height * Z + 12
        if x + w > a.width:
            x, y, rowh = 0, y + rowh + 4, 0
        pos.append((x, y))
        x += w + 4
        rowh = max(rowh, h)
    sheet = Image.new('RGBA', (a.width, y + rowh + 4), (40, 40, 60, 255))
    dr = ImageDraw.Draw(sheet)
    for (name, im), (x, y) in zip(tiles, pos):
        dr.text((x, y), name, fill=(255, 255, 0, 255))
        big = im.resize((im.width * Z, im.height * Z), Image.NEAREST)
        sheet.alpha_composite(big, (x, y + 12))
    sheet.convert('RGB').save(a.out)
    print(len(tiles), 'cells ->', a.out, sheet.size)


if __name__ == '__main__':
    main()
