"""Item cards: item name + description baked into 256x128 pictures (only rows 0-75 show), PAK (1, 3) items
0-147 and (1, 4) items 148-282; card n = files 2n (12-byte header + 8bpp pixels) and 2n+1 (u32 count +
BGR555 palette). The Japanese also exists as text: names in the item table (3, 4, 0), descriptions in
(0, 6, 230, item, 4) (Shift-JIS, CRLF between rows).

Each card is a grey plate with a repeating texture, black letters with a white (+1, +1) shadow, a name row
(ruby above it, stats to its right) and a description block right of the item picture. The plate comes from
the per-pixel most common colour over all cards; the name (up to the stats) and the description are wiped
repainted with it and the English is drawn with font/latin.txt.

    .venv/Scripts/python -X utf8 tools/itemcards.py extract   -> script/ja/items.json
    .venv/Scripts/python -X utf8 tools/itemcards.py check [FILE] -> script/en/items.json (or FILE's items) fit
    .venv/Scripts/python -X utf8 tools/itemcards.py [OUT_DIR] -> before/after PNG sheets for review
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pak  # noqa: E402
import redraw  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'items.json', ROOT / 'script' / 'en' / 'items.json'
GROUPS = ((1, 3), (1, 4))
FIRST_4 = 148                      # first item in (1, 4)
COUNT = 283
TABLE, DESCS = (3, 4, 0), (0, 6, 230)
W, SHOW = 256, 76                  # rows below SHOW are never on screen
NAME_X, NAME_Y = 3, 8              # name glyph top-left (latin.txt rows; caps on rows 3-9)
DESC_BOX = (50, 22, 252, 72)       # description: 4 rows of 12 px
DESC_ROWS, DESC_PITCH = 4, 12
# Goods cards (consumables, newspapers): PAK (1, 2), same layout; card K shows goods record GOODS_CARDS[K - 1]
# (card 0 is blank). Text from script/en/goods.json (itemtext.py).
GOODS = (1, 2)
USE_BOX, POWER_BOX = (138, 1, 181, 21), (195, 1, 230, 21)     # wiped and relettered; digits start at x 232
GOODS_CARDS = [1, 2, 3, 13, 14, 15, 16, 19, 20, 21, 22, 29, 30, 31, 33, 38, 39, 46, 47, 48, 49, 50, 51, 52, 53, 62,
               69, 85, 87, 91, 93, 104, 106, 114, 116, 117, 118, 119, *range(141, 156)]


def files(n):
    if isinstance(n, str):                     # 'gK': goods card K
        k = int(n[1:])
        return GOODS + (2 * k,), GOODS + (2 * k + 1,)
    path = GROUPS[n >= FIRST_4]
    k = n - FIRST_4 if n >= FIRST_4 else n
    return path + (2 * k,), path + (2 * k + 1,)


def load(p, n):
    img, pal = (pak.read(p, f) for f in files(n))
    cols = []
    for k in range(int.from_bytes(pal[:4], 'little')):
        c = int.from_bytes(pal[4 + 2 * k:6 + 2 * k], 'little')
        cols.append(((c & 31) * 8, (c >> 5 & 31) * 8, (c >> 10 & 31) * 8))
    return cols, bytearray(img[12:]), img[:12]


def extract(p):
    table = pak.read(p, TABLE)
    names = [m.group().decode('cp932') for m in re.finditer(rb'(?:[\x81-\x9f\xe0-\xfc][\x40-\xfc]|[\x21-\x7e])+(?=\x00)',
                                                              table) if len(m.group()) >= 4 and m.group()[0] >= 0x81]
    assert len(names) == COUNT, len(names)
    out = {}
    for n, name in enumerate(names):
        desc = pak.read(p, DESCS + (n, 4)).rstrip(b'\0').decode('cp932').replace('\r\n', '')
        out[f'{n:03}'] = {'name': name, 'desc': desc, 'name_px': name_room(p, n)}
    JA.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(out), 'items ->', JA)


_PLATE = {}


def plate(p, goods=False):
    """(r, g, b) per pixel: the most common texture grey at that spot over all equipment (or goods) cards
    (black letters and their white shadow don't vote; the border keeps whatever wins). Separate plates: the
    equipment stat icons sit where goods cards have their labels."""
    if goods not in _PLATE:
        counts = [Counter() for _ in range(W * SHOW)]
        for n in ([f'g{k}' for k in range(1, len(GOODS_CARDS) + 1)] if goods else range(COUNT)):
            cols, px, _ = load(p, n)
            for i in range(W * SHOW):
                c = cols[px[i]]
                counts[i][c] += 1 if 450 <= sum(c) <= 700 else 1e-6
        _PLATE[goods] = [c.most_common(1)[0][0] for c in counts]
    return _PLATE[goods]


def name_cols(p, n):
    """(end of the Japanese name's ink incl. ruby, start of the stats) in pixels: the first gap of 8+ ink-free
    columns after the name (rows 1-21 for the ink, 10-21 for the stats; ruby ends on row 8)."""
    cols, px, _ = load(p, n)

    def gap_end(y0):
        busy = [any(sum(cols[px[y * W + x]]) < 150 for y in range(y0, 22)) for x in range(W)]
        x, gap = NAME_X, 0
        while x < W - 4 and gap < 8:
            gap = 0 if busy[x] else gap + 1
            x += 1
        return x - gap, x, busy

    ink = gap_end(1)[0]
    _, x, busy = gap_end(10)
    while x < W - 4 and not busy[x]:
        x += 1
    return ink, x


def name_room(p, n):
    """Pixels from NAME_X to the stats."""
    return name_cols(p, n)[1] - NAME_X - 4


def wrap(text, width=DESC_BOX[2] - DESC_BOX[0] - 1):
    lines = []
    for para in text.split('\n'):
        line = ''
        for word in para.split(' '):
            t = f'{line} {word}' if line else word
            if redraw.text_width(t) <= width or not line:
                line = t
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def problems(en, ja):
    out = []
    for k, item in ja.items():
        e = en.get(k)
        if not e:
            out.append(f'{k}: missing')
            continue
        if redraw.text_width(e['name']) > item['name_px']:
            out.append(f"{k}: name {e['name']!r} {redraw.text_width(e['name'])} px > {item['name_px']}")
        lines = wrap(e['desc'])
        if len(lines) > DESC_ROWS or any(redraw.text_width(t) > DESC_BOX[2] - DESC_BOX[0] - 1 for t in lines):
            out.append(f"{k}: desc needs {len(lines)} rows (max {DESC_ROWS}): {lines}")
        bad = sorted({c for c in e['name'] + e['desc'] if c != '\n' and not redraw._glyph_cols(c)[1] and c != ' '})
        if bad:
            out.append(f'{k}: no glyph for {bad}')
    return out


def card(p, n, item):
    cols, px, head = load(p, n)
    pl = plate(p, isinstance(n, str))
    black = min(range(1, len(cols)), key=lambda i: sum(cols[i]))
    white = max(range(1, len(cols)), key=lambda i: sum(cols[i]))
    near = {}

    def nearest(rgb):
        if rgb not in near:
            near[rgb] = min(range(1, len(cols)), key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], rgb)))
        return near[rgb]

    ink, stats = name_cols(p, n)
    # wipe only as far as either name reaches: on cards without stats the plate there holds other cards' icons
    right = min(stats - 3, max(ink, NAME_X + redraw.text_width(item['name'])) + 4)
    wipe = [(1, 1, right, 21), DESC_BOX]
    labels = []
    if item.get('use'):                 # goods: <味方用>/<攻撃用> and 効果力 sit at fixed spots; the icon between stays
        wipe += [USE_BOX, POWER_BOX]
        labels = [(item['use'], USE_BOX[0] + 2), ('Power', POWER_BOX[0] + 2)]
    for x0, y0, x1, y1 in wipe:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px[y * W + x] = nearest(pl[y * W + x])     # palettes differ slightly: repaint it all
    lines = wrap(item['desc'])
    assert len(lines) <= DESC_ROWS, (n, lines)
    pts = redraw.text_pixels(item['name'], NAME_X, NAME_Y)
    for t, x in labels:
        pts |= redraw.text_pixels(t, x, NAME_Y)
    for r, t in enumerate(lines):
        pts |= redraw.text_pixels(t, DESC_BOX[0] + 1, DESC_BOX[1] - 2 + r * DESC_PITCH)
    for x, y in pts:
        if (x + 1, y + 1) not in pts:
            px[(y + 1) * W + x + 1] = white
    for x, y in pts:
        px[y * W + x] = black
    pak.write(p, files(n)[0], head + bytes(px))


def goods_items(p) -> dict:
    """'gK' -> {'name', 'desc'} for the goods cards, from script/en/goods.json."""
    import itemtext
    goods = json.loads(itemtext.GOODS_EN.read_text('utf-8'))
    table = pak.read(p, itemtext.GOODS)
    out = {}
    for k, rec in enumerate(GOODS_CARDS, 1):
        use = None if rec >= 141 else '<Enemy>' if table[rec * itemtext.GOODS_REC + 48] else '<Ally>'  # newspapers: no stats
        out[f'g{k}'] = {'name': goods['names'][f'{rec:03}'], 'use': use,
                        'desc': goods['descs'][f'{itemtext.goods_desc(table, rec):03}']}
    return out


def patch(p):
    en = json.loads(EN.read_text('utf-8'))
    for k, item in sorted(en.items()):
        card(p, int(k), item)
    for k, item in goods_items(p).items():
        card(p, k, item)


def to_image(cols, px):
    im = Image.new('P', (W, SHOW))
    im.putpalette([v for c in cols for v in c] + [0, 255, 0] * (256 - len(cols)))
    im.putdata(bytes(px[:W * SHOW]))
    return im.convert('RGB')


def preview(out: Path):
    import build
    _, orig = build.load()
    _, p = build.load()
    patch(p)
    out.mkdir(parents=True, exist_ok=True)
    per = 16
    keys = list(range(COUNT)) + [f'g{k}' for k in range(1, len(GOODS_CARDS) + 1)]
    for k in range(0, len(keys), per):
        sheet = Image.new('RGB', (2 * W + 6, per * (SHOW + 12)), (40, 40, 60))
        d = ImageDraw.Draw(sheet)
        for j, n in enumerate(keys[k:k + per]):
            y = j * (SHOW + 12)
            d.text((2, y), f'{n:03}' if isinstance(n, int) else n, fill='yellow')
            sheet.paste(to_image(*load(orig, n)[:2]), (0, y + 12))
            sheet.paste(to_image(*load(p, n)[:2]), (W + 6, y + 12))
        sheet.save(out / f'items_{k // per:02d}.png')
    print(len(keys), 'cards ->', out)


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg in ('extract', 'check'):
        import build
        _, p = build.load()
        if arg == 'extract':
            extract(p)
        else:
            en = json.loads(Path(sys.argv[2] if len(sys.argv) > 2 else EN).read_text('utf-8'))
            ja = json.loads(JA.read_text('utf-8'))
            bad = problems(en, ja if len(sys.argv) < 3 else {k: ja[k] for k in en})
            print('\n'.join(bad) or 'ok')
            sys.exit(1 if bad else 0)
    else:
        preview(Path(arg) if arg else ROOT / 'work' / 'qa' / 'items')
