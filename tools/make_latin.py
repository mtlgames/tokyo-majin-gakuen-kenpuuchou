"""One-off: convert ASCII glyphs of a BDF font into font/latin.txt (stroke pixels only; font.py adds the shadow).
Source used: X11 misc-fixed 6x12 (public domain),
https://gitlab.freedesktop.org/xorg/font/misc-misc/-/raw/master/6x12.bdf
Usage: .venv/Scripts/python tools/make_latin.py path/to/6x12.bdf"""
import sys
from pathlib import Path

CELL_W, CELL_H = 6, 12          # one letter = half of a 12x12 game cell
OUT = Path(__file__).resolve().parent.parent / 'font' / 'latin.txt'


def main(bdf):
    ascent = 0
    glyphs, cur = {}, None
    for line in Path(bdf).read_text().splitlines():
        k, _, v = line.partition(' ')
        if k == 'FONT_ASCENT':
            ascent = int(v)
        elif k == 'ENCODING':
            cur = {'code': int(v), 'bits': []}
        elif k == 'BBX' and cur is not None:
            cur['bbx'] = list(map(int, v.split()))
        elif k == 'BITMAP' and cur is not None:
            cur['in'] = True
        elif k == 'ENDCHAR' and cur is not None:
            if 0x20 <= cur['code'] < 0x7F:
                glyphs[cur['code']] = cur
            cur = None
        elif cur is not None and cur.get('in'):
            cur['bits'].append(int(line, 16))
    out = ['# =<ascii hex> <advance px>, then 12 rows of stroke pixels (#). Edit freely.']
    for code in range(0x20, 0x7F):
        g = glyphs[code]
        w, h, xoff, yoff = g['bbx']
        nbits = (w + 7) // 8 * 8
        grid = [['.'] * CELL_W for _ in range(CELL_H)]
        top = ascent - (yoff + h)
        for r, bits in enumerate(g['bits']):
            for c in range(w):
                if bits >> (nbits - 1 - c) & 1 and 0 <= top + r < CELL_H and 0 <= xoff + c < CELL_W:
                    grid[top + r][xoff + c] = '#'
        out.append(f'={code:02x} {CELL_W}')
        out += [''.join(row) for row in grid]
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text('\n'.join(out) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main(sys.argv[1])
