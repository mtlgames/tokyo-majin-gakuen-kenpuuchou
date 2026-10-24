"""English text in full-screen pictures: chapter title cards and transition screens (dates, times, poems,
the opening feng-shui narration, end-of-part credits). Text: script/bgtext.json.

Pictures are 256x192 8bpp linear, stored as a palette file (u32 count + BGR555 colours), a 256x128 top half
and a 256x64 bottom half (each with a 12-byte header). Transition screens are triplets in PAK (1, 5, group):
image n = files 3n..3n+2. Title cards (script image ch100NN) are in (1, 6, 90): image n = files 4n+1..4n+3
(4n is an animation header); colour 0 is transparent there.

The Japanese is wiped (whole picture to black, or only inside the given boxes) and English is drawn with a
TrueType font from font/, anti-aliased against black and mapped to the nearest colour of the picture's own
palette, so palettes stay untouched.

    .venv/Scripts/python -X utf8 tools/bgtext.py [OUT_DIR]   -> before/after PNG sheets for review
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pak  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / 'script' / 'bgtext.json'
FONTS = str(ROOT / 'font') + '/'
SCREENS = (1, 5)
CARDS = (1, 6, 90)
W, H = 256, 192


def _font(name, size):
    return ImageFont.truetype(FONTS + name, size)


def files(path, n):
    """(palette, top, bottom) leaf paths of picture n."""
    if path == CARDS:
        return tuple(path + (4 * n + k,) for k in (1, 2, 3))
    return tuple(path + (3 * n + k,) for k in (0, 1, 2))


def load(p, path, n):
    pal, top, bot = (pak.read(p, f) for f in files(path, n))
    cols = []
    for k in range(int.from_bytes(pal[:4], 'little')):
        c = int.from_bytes(pal[4 + 2 * k:6 + 2 * k], 'little')
        cols.append(((c & 31) * 255 // 31, (c >> 5 & 31) * 255 // 31, (c >> 10 & 31) * 255 // 31))
    return cols, bytearray(top[12:] + bot[12:]), top[:12], bot[:12]


def save(p, path, n, px, top_head, bot_head):
    _, top, bot = files(path, n)
    pak.write(p, top, top_head + bytes(px[:W * 128]))
    pak.write(p, bot, bot_head + bytes(px[W * 128:]))


def to_image(cols, px):
    im = Image.new('P', (W, H))
    flat = [v for c in cols for v in c]
    im.putpalette(flat + [0, 255, 0] * (256 - len(cols)))
    im.putdata(bytes(px))
    return im.convert('RGB')


def ink_of(cols, px, box=(0, 0, W - 1, H - 1), skip=()):
    """Brightest frequent colour inside box: the Japanese text's ink."""
    x0, y0, x1, y1 = box
    count = {}
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            i = px[y * W + x]
            count[i] = count.get(i, 0) + 1
    lum = {i: sum(cols[i]) for i in count if i < len(cols) and i not in skip}
    top = max(lum.values())
    return max((i for i in lum if lum[i] >= top * 0.8), key=lambda i: count[i])


def text_bbox(cols, px, box=(0, 0, W - 1, H - 1), floor=60):
    x0, y0, x1, y1 = box
    pts = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)
           if px[y * W + x] < len(cols) and sum(cols[px[y * W + x]]) > floor]
    if not pts:
        return box
    return min(x for x, _ in pts), min(y for _, y in pts), max(x for x, _ in pts), max(y for _, y in pts)


def nearest(cols, rgb, allowed):
    return min(allowed, key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], rgb)))


def layout(lines, font_name, size, width):
    """Shrink the font until every line fits width; returns the font and line height."""
    while True:
        f = _font(font_name, size)
        if all(f.getlength(t) <= width for t in lines) or size <= 8:
            asc, desc = f.getmetrics()
            return f, asc + desc
        size -= 1


def render(lines, fonts, box, top=None, gap=0, align='c'):
    """Greyscale mask (W x H) with lines inside box. fonts: one (font, line height) per line."""
    x0, y0, x1, y1 = box
    mask = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(mask)
    total = sum(lh for _, lh in fonts) + gap * (len(lines) - 1)
    y = top if top is not None else (y0 + y1 + 1 - total) // 2
    for t, (f, lh) in zip(lines, fonts):
        w = f.getlength(t)
        x = x0 + {'c': (x1 - x0 + 1 - w) / 2, 'l': 0, 'r': x1 - x0 + 1 - w}[align]
        # a run of dashes is one solid rule (the fonts leave gaps between em dashes)
        for k, part in enumerate(t.split('—')):
            if k:
                dw = f.getlength('—')
                mid = y + f.getbbox('x')[1] + (f.getbbox('x')[3] - f.getbbox('x')[1]) // 2
                d.line((round(x), mid, round(x + dw), mid), fill=255, width=max(1, f.size // 12))
                x += dw
            d.text((round(x), y), part, font=f, fill=255)
            x += f.getlength(part)
        y += lh + gap
    return mask


def paint(cols, px, mask, ink, allowed, transparent=None):
    """Mask alpha blends ink over black; each pixel takes the nearest allowed palette colour."""
    cache = {}
    for i, a in enumerate(mask.tobytes()):
        if not a:
            continue
        if a < 40 and transparent is not None:
            continue                       # keep card edges crisp over the art behind
        rgb = tuple(c * a // 255 for c in ink)
        if rgb not in cache:
            cache[rgb] = nearest(cols, rgb, allowed)
        px[i] = cache[rgb]


def screen(p, item, poems):
    g, n = map(int, item['img'].split('/'))
    path = SCREENS + (g,)
    cols, px, th, bh = load(p, path, n)
    black = nearest(cols, (0, 0, 0), range(len(cols)))
    allowed = range(len(cols))
    for b in item.get('boxes') or [{}]:
        box = tuple(b.get('box', (0, 0, W - 1, H - 1)))
        ink = cols[ink_of(cols, px, box)]
        bb = text_bbox(cols, px, box)
        if 'poem' in b:
            poem = poems[b['poem']]
            lines, shown = poem['lines'], b['show']
            top, gap = poem.get('top'), poem.get('gap', 0)
        else:
            lines, shown = b['lines'], len(b['lines'])
            top, gap = b.get('top'), b.get('gap', 0)
            poem = b
        # one font size for the whole block, from the full text, so partial reveals keep line positions
        f, lh = layout(lines, poem.get('font', 'texgyrepagella-bold.otf'), poem.get('size', 14), 248)
        fl = [(f, poem.get('lh', lh))] * len(lines)
        # a whole-screen block is centred on the Japanese text
        area = box if 'box' in b else (0, bb[1], W - 1, bb[3])
        if top is None:
            total = sum(lh for _, lh in fl) + gap * (len(lines) - 1)
            top = (area[1] + area[3] + 1 - total) // 2
        mask = render(lines[:shown], fl[:shown], area, top=top, gap=gap)
        x0, y0, x1, y1 = box
        for y in range(y0, y1 + 1):
            px[y * W + x0:y * W + x1 + 1] = bytes([black]) * (x1 - x0 + 1)
        paint(cols, px, mask, ink, allowed)
    save(p, path, n, px, th, bh)
    return path, n


def card(p, n, item, style):
    cols, px, th, bh = load(p, CARDS, n)
    ink = cols[ink_of(cols, px, skip={0})]
    dark = min(range(1, len(cols)), key=lambda i: sum(cols[i]))
    # rows of the Japanese: header (第壱話), reading (furigana), title
    rows = [y for y in range(H) if any(px[y * W + x] for x in range(W))]
    bands, start = [], rows[0]
    for a, b in zip(rows, rows[1:] + [None]):
        if b != a + 1:
            bands.append((start, a))
            start = b
    head, reading, title = bands[0], bands[1], (bands[2][0], bands[-1][1])
    px[:] = bytes(len(px))
    mask = Image.new('L', (W, H), 0)
    for text, band, font_name, size in ((item['head'], head, style['head_font'], style['head_size']),
                                         (item.get('reading', ''), reading, style['reading_font'],
                                          style['reading_size']),
                                         (item['title'], title, style['title_font'], style['title_size'])):
        if not text:
            continue
        f, lh = layout([text], font_name, size, 244)
        m = render([text], [(f, lh)], (0, band[0], W - 1, band[1]))
        mask.paste(255, mask=m)
    # dark outline, as on the Japanese cards, so the red reads over the moving art
    edge = mask.point(lambda a: 255 if a >= 40 else 0).filter(ImageFilter.MaxFilter(3))
    for i, a in enumerate(edge.tobytes()):
        if a:
            px[i] = dark
    paint(cols, px, mask, ink, range(1, len(cols)), transparent=0)
    save(p, CARDS, n, px, th, bh)
    return CARDS, n


# Save/load chapter cards 000/009: 80x160 cells (cell y -64..95). Tile sheets 023, 027, ... 275 hold the art:
# two per slot (bright, dim; 015/019 are the blank plaque); slots in this order of text cards (index into spec['cards']).
# The Japanese is painted into the art at cell y ~52-95.
SAVE_ORDER = list(range(23)) + [26, 23, 24, 27, 29, 30, 28, 31, 25]
SAVE_W = 78                                         # text width inside the 1-px card edge


def wrap(text, width):
    """Greedy word wrap into at most 2 lines; a '\\n' in the text forces the split."""
    import redraw
    lines = []
    if '\n' in text:
        lines = text.split('\n')
    for word in [] if lines else text.split():
        if lines and redraw.text_width(lines[-1] + ' ' + word) <= width:
            lines[-1] += ' ' + word
        else:
            lines.append(word)
    assert len(lines) <= 2 and all(redraw.text_width(t) <= width for t in lines), f'{text!r} needs 3 lines'
    return lines


def save_card_spec(cards):
    import redraw
    files = []
    for k, n in enumerate(SAVE_ORDER):
        item = cards[n]
        head = item['head']
        if redraw.text_width(head) > SAVE_W:
            head = head.replace('Chapter', 'Ch.')
        title = wrap(item.get('save', item['title']), SAVE_W)
        rows = [{'box': [1, 46, 78, 95], 'text': '', 'style': {'fill': 1}},     # the kanji header starts ~y 47
                {'box': [1, 53, 78, 65], 'text': head}]
        ys = [[1, 72, 78, 84]] if len(title) == 1 else [[1, 67, 78, 79], [1, 80, 78, 92]]
        rows += [{'box': b, 'text': t} for b, t in zip(ys, title)]
        for g in (23 + 8 * k, 27 + 8 * k):            # tile sheets: bright, dim (15/19 = the blank plaque)
            files.append({'ncer': '0/9/26', 'ncgr': f'0/9/{g}', 'style': {'ink': 15, 'erase': [15]},
                          'cells': {'0': rows}})       # every card cell has the same layout as 026
    return {'files': files}


def patch(p):
    import redraw
    spec = json.loads(SPEC.read_text('utf-8'))
    redraw.apply_spec(p, save_card_spec(spec['cards']))
    done = [card(p, n, item, spec['card_style']) for n, item in enumerate(spec['cards'])]
    done += [screen(p, item, spec['poems']) for item in spec['screens']]
    return done


def preview(out: Path):
    import build
    _, orig = build.load()
    _, p = build.load()
    done = patch(p)
    out.mkdir(parents=True, exist_ok=True)
    pairs = []
    for path, n in done:
        a = to_image(*load(orig, path, n)[:2])
        b = to_image(*load(p, path, n)[:2])
        pairs.append((f'{path[-1]}/{n}', a, b))
    per = 12
    for k in range(0, len(pairs), per):
        chunk = pairs[k:k + per]
        sheet = Image.new('RGB', (2 * W + 6, len(chunk) * (H + 14)), (40, 40, 60))
        d = ImageDraw.Draw(sheet)
        for j, (label, a, b) in enumerate(chunk):
            y = j * (H + 14)
            d.text((2, y), label, fill='yellow')
            sheet.paste(a, (0, y + 14))
            sheet.paste(b, (W + 6, y + 14))
        sheet.save(out / f'bgtext_{k // per:02d}.png')
    print(len(pairs), 'pictures ->', out)


if __name__ == '__main__':
    preview(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'work' / 'qa' / 'bgtext')
