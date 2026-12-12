"""Chapter-end staff roll: pre-rendered pages (0,15,12)..(0,15,52) (cast of the chapter, name / voice) and
(0,15,53)..(0,15,59) (staff; 56 is blank, 11 a 'kari' placeholder). Each page: leaf 0 4bpp tiles, 1 map (32x24), 2 palette; colour 0 is transparent.
(0,15,62) is the same roll as Shift-JIS source text; the game shows only the pictures.

script/en/credpages.json: {"<page>": [row, ...]}, one entry per text row of the Japanese page, top to bottom;
a tab splits a row into the page's columns (each segment goes at the x of the matching Japanese segment).
The page is cleared to transparent and the English drawn in the game's pixel font (bgtext.map_pic 'clear').

    .venv/Scripts/python -X utf8 tools/credpages.py   -> rows and segments of each Japanese page
"""
import json
from pathlib import Path

import bgtext
import pak

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / 'script' / 'en' / 'credpages.json'
PAGES = range(12, 60)
GAP = 14         # px of blank columns that separate two segments of a row


def rows(p, k):
    """[(y0, y1, [x of each segment])] of the Japanese text on page k."""
    _, _, nib, _ = bgtext.map_decode(p, (0, 15, k), 0, 2, 1)
    W, H = bgtext.W, bgtext.H
    ys = [y for y in range(H) if any(nib[y * W + x] for x in range(W))]
    bands = []
    for y in ys:
        if bands and y == bands[-1][1] + 1:
            bands[-1][1] = y
        else:
            bands.append([y, y])
    out = []
    for y0, y1 in bands:
        xs = [x for x in range(W) if any(nib[y * W + x] for y in range(y0, y1 + 1))]
        segs = [xs[0]] + [b for a, b in zip(xs, xs[1:]) if b - a > GAP]
        out.append((y0, y1, segs))
    return out


def items(p):
    spec = json.loads(SPEC.read_text('utf-8'))
    # every page loads into the same VRAM slot, so a page may use as many tiles as the biggest Japanese page
    # shortcut: slot size not read from VRAM; check in game if a page shows garbage tiles
    room = max(len(pak.read(p, (0, 15, k, 0))) for k in PAGES) // 32
    out = []
    for key, en in spec.items():
        if key.startswith('_'):
            continue
        k = int(key)
        rs = rows(p, k)
        assert len(rs) == len(en), f'page {k}: {len(en)} rows, Japanese has {len(rs)}'
        boxes = [{'box': [0, 0, 255, 191], 'clear': True}]
        for (y0, y1, segs), row in zip(rs, en):
            parts = row.split('\t')
            assert len(parts) <= len(segs), f'page {k} {row!r}: {len(parts)} parts, {len(segs)} segments'
            ends = segs[1:len(parts)] + [255]
            for x, x1, t in zip(segs, ends, parts):
                if t:
                    # the Japanese rows are 12-13 px tall; latin caps sit on rows 3-9 of the 12-px cell
                    boxes.append({'box': [max(0, x - 1), max(0, y0 - 2), x1 - 1, min(191, y0 + 11)],
                                  'x': x, 'top': y0 - 1, 'lines': [t], 'wipe': False})
        out.append({'dir': f'0/15/{k}', 'pal': 2, 'map': 1, 'boxes': boxes, 'room': room})
    return out


if __name__ == '__main__':
    import build
    _, p = build.load()
    for k in PAGES:
        print(k, [(y0, y1 - y0 + 1, segs) for y0, y1, segs in rows(p, k)])
