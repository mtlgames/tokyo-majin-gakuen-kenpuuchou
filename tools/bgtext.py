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
import math
import random
import re
import struct
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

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


def render(lines, fonts, box, top=None, gap=0, align='c', size=(W, H)):
    """Greyscale mask (size) with lines inside box. fonts: one (font, line height) per line."""
    x0, y0, x1, y1 = box
    mask = Image.new('L', size, 0)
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


# Letter colour tests for photo_pic boxes (PS1 repo TEXT): 'dark' print on paper or a map (every channel <= the
# box's 'dark', default 150); 'red' red letters (green and blue <= the box's 'ratio' x red, default 0.45: lower
# on a cloth that is itself reddish); 'light' grey/white letters on a mid colour; 'white' white letters on
# bright art; 'chalk' any chalk colour on a dark blackboard.
TEXT = {'light': lambda r, g, b: g >= 100 <= b, 'white': lambda *c: min(c) >= 170, 'chalk': lambda *c: sum(c) >= 180,
        'gold': lambda r, g, b: r >= 60}     # engraved letters on a black plaque


def _poly(pts):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon([tuple(q) for q in pts], fill=255)
    return m


def photo_pic(p, item):
    """Text in a photo-like picture (signs, maps, a newspaper, cards, letters, a blackboard; ported from the PS1
    repo's photo() and redraw()). Each box: its letters (colour test 'inpaint', TEXT or 'dark', inside 'within'
    when given: a polygon, e.g. a tilted card's outline) are filled by diffusion from the edge, which matches the
    art's blur, or with a flat 'fill' colour; then 'lines' are drawn in 'ink' inside 'text_box' (default box),
    turned 'angle' degrees anticlockwise about its centre, softened by 'blur' px and clipped to 'within'.
    Changed pixels take the nearest palette colour."""
    g, n = map(int, item['img'].split('/'))
    path = SCREENS + (g,)
    cols, px, th, bh = load(p, path, n)
    img = to_image(cols, px)
    hole, filled = Image.new('L', (W, H), 0), Image.new('L', (W, H), 0)
    for b in item['photo']:
        if 'disc' in b:         # [cx, cy, r]: a round label (compass); box and within from it
            cx, cy, r = b['disc']
            b['box'] = [cx - r, cy - r, cx + r, cy + r]
            b['within'] = [(cx + r * math.cos(a * math.pi / 16), cy + r * math.sin(a * math.pi / 16)) for a in range(32)]
        x0, y0, x1, y1 = b['box']
        m = Image.new('L', (W, H), 0)
        m.paste(255, (x0, y0, x1 + 1, y1 + 1))
        if 'within' in b:
            m = ImageChops.multiply(_poly(b['within']), m)
        kind, dark, ratio = b.get('inpaint', 'dark'), b.get('dark', 150), b.get('ratio', 0.45)
        test = TEXT.get(kind) or (lambda r, g, bl: r >= 100 and max(g, bl) <= r * ratio if kind == 'red'
                                  else max(r, g, bl) <= dark)
        letters = Image.new('L', (W, H), 0)
        letters.putdata([255 if test(*cols[v]) else 0 for v in px])
        m = ImageChops.multiply(letters.filter(ImageFilter.MaxFilter(3)), m)
        if 'fill' in b:         # sharp drawn art (compass discs): one flat colour, diffusion would smudge it
            img.paste(tuple(b['fill']), mask=m)
            filled.paste(255, mask=m)
        else:
            hole.paste(255, mask=m)
    for _ in range(300):
        img.paste(img.filter(ImageFilter.BoxBlur(1)), mask=hole)
    text = Image.new('L', (W, H), 0)
    for b in item['photo']:
        if not b.get('lines'):
            continue
        tb = b.get('text_box', b['box'])
        name = b.get('font', 'LiberationSansNarrow-Bold.ttf')
        f, lh = layout(b['lines'], name, b.get('size', 12), tb[2] - tb[0] + 1)
        lh = b.get('lh', lh)
        if 'angle' in b:        # drawn 4x, turned, then shrunk, so slanted strokes stay smooth and whole
            S = 4
            big = render(b['lines'], [(_font(name, f.size * S), lh * S)] * len(b['lines']), [v * S for v in tb],
                         gap=b.get('gap', 0) * S, size=(W * S, H * S))
            mask = big.rotate(b['angle'], Image.BICUBIC, center=((tb[0] + tb[2] + 1) * S / 2,
                                                                 (tb[1] + tb[3] + 1) * S / 2)).resize((W, H), Image.BOX)
        else:
            mask = render(b['lines'], [(f, lh)] * len(b['lines']), tb, gap=b.get('gap', 0))
        if b.get('blur', 0.3):
            mask = mask.filter(ImageFilter.GaussianBlur(b.get('blur', 0.3)))
        if 'within' in b:
            mask = ImageChops.multiply(mask, _poly(b['within']))
        img.paste(Image.new('RGB', (W, H), tuple(b['ink'])), mask=mask)
        text.paste(255, mask=mask.point(lambda a: 255 if a else 0))
    hole = ImageChops.lighter(hole, filled)
    changed, cache, allowed = ImageChops.lighter(hole, text).tobytes(), {}, range(len(cols))
    for i, rgb in enumerate(img.getdata()):
        if changed[i]:
            if rgb not in cache:
                cache[rgb] = nearest(cols, rgb, allowed)
            px[i] = cache[rgb]
    save(p, path, n, px, th, bh)
    return path, n


def paper(img):
    """Lit paper under a page that is nearly all text (Dr. Faust letters), as greys: the light is a high-rank local
    filter of the luminance (letters are darker than the paper), black patches pulled out over a few passes."""
    small = img.convert('L').resize((W // 2, H // 2), Image.BILINEAR)
    for _ in range(3):
        env = small.filter(ImageFilter.RankFilter(15, 15 * 15 * 3 // 4)).filter(ImageFilter.GaussianBlur(4))
        small.putdata([e if v < e - 25 else v for v, e in zip(small.getdata(), env.getdata())])
    env = env.resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2))
    rnd = random.Random(0)
    return env, [(c, c, c) for v in env.getdata() for c in [max(0, min(255, v + rnd.randint(-6, 6)))]]


RANSOM = {      # style code -> (text colour, patch colour or None); patches are cut-out letters glued on
    '': ((40, 40, 40), None), 'r': ((215, 30, 30), None), 'g': ((30, 140, 40), None), 'b': ((40, 50, 190), None),
    'p': ((140, 40, 150), None), 'B': ((240, 240, 240), (10, 10, 10)), 'K': ((60, 200, 60), (10, 10, 10)),
    'R': ((230, 40, 40), (10, 10, 10)), 'G': ((25, 25, 25), (150, 150, 150)), 'Y': ((30, 30, 30), (240, 235, 190)),
    'W': ((30, 30, 30), (250, 250, 250))}


def ransom_pic(p, item):
    """A ransom-note collage over regenerated paper (PS1 repo ransom(), wording shared): item['ransom'] lines of
    words flowing left to right; {X:words} styles them (RANSOM codes: colour, or a tilted patch in a random font),
    {rep:WORD} / {repr:WORD} a block of the word in tiny print (red), as the Japanese pages' 事件事件 grids."""
    g, n = map(int, item['img'].split('/'))
    path = SCREENS + (g,)
    cols, px, th, bh = load(p, path, n)
    light, grey = paper(to_image(cols, px))
    page = Image.new('RGB', (W, H))
    page.putdata(grey)
    layer = Image.new('RGBA', (W, H))
    rnd = random.Random(item['img'])
    size, lh, x0 = item.get('size', 9), item.get('lh', 13), item.get('x', 6)
    body = _font('texgyrepagella-bold.otf', size)
    tiny = _font('LiberationSansNarrow-Regular.ttf', 7)
    x, y = x0, item.get('y', 6)
    for line in item['ransom']:
        # a styled run's trailing punctuation ("{B:word}.") follows it with no space, in body print
        for m in re.finditer(r'\{(\w+):([^}]*)\}([^\s{]*)|\S+', line):
            style, text = (m[1], m[2]) if m[1] is not None else ('', m[0])
            tail = m[3] if m[1] is not None else ''
            if style in ('rep', 'repr'):
                row = ' '.join([text] * item.get('rep', 3))
                tile = Image.new('RGBA', (round(tiny.getlength(row)) + 1, 2 * 6 + 2))    # 2 rows fit the line pitch
                d = ImageDraw.Draw(tile)
                d.fontmode = '1'
                for k in range(2):
                    d.text((0, k * 6 - 1), row, font=tiny, fill=RANSOM['r' if style == 'repr' else ''][0])
            elif RANSOM[style][1] is None:
                tile = Image.new('RGBA', (round(body.getlength(text)) + 1, lh))
                ImageDraw.Draw(tile).text((0, lh // 2), text, font=body, fill=RANSOM[style][0], anchor='lm')
            else:
                f = _font(rnd.choice(['Anton-Regular.ttf', 'texgyrepagella-bold.otf', 'LiberationSansNarrow-Bold.ttf']),
                          size + rnd.choice((1, 2, 4)))
                tw, (a, b) = round(f.getlength(text)), (f.getbbox('Hg')[1], f.getbbox('Hg')[3])
                tile = Image.new('RGBA', (tw + 4, b - a + 4), RANSOM[style][1] + (255,))
                ImageDraw.Draw(tile).text((2, 2 - a), text, font=f, fill=RANSOM[style][0])
                tile = tile.rotate(rnd.uniform(-7, 7), Image.BICUBIC, expand=True)
            if tail:
                both = Image.new('RGBA', (tile.width + round(body.getlength(tail)) + 1, max(tile.height, lh)))
                both.alpha_composite(tile, (0, (both.height - tile.height) // 2))
                ImageDraw.Draw(both).text((tile.width, both.height // 2), tail, font=body, fill=RANSOM[''][0],
                                          anchor='lm')
                tile = both
            if x + tile.width > W - 4 and x > x0:
                x, y = x0, y + lh
            layer.alpha_composite(tile, (x, y + (lh - tile.height) // 2))
            x += tile.width + round(body.getlength(' '))
        x, y = x0, y + lh
    assert y <= item.get('bottom', 150), (item['img'], y)     # the dialogue box covers the rest
    peak = max(light.getdata())
    shade = light.point(lambda v: min(255, v * 255 // peak + 40))      # ink and patches dim in the dark corners
    lit = ImageChops.multiply(layer.convert('RGB'), Image.merge('RGB', [shade] * 3))
    page.paste(lit, mask=layer.getchannel('A'))
    cache, allowed = {}, range(len(cols))
    for i, rgb in enumerate(page.getdata()):
        if rgb not in cache:
            cache[rgb] = nearest(cols, rgb, allowed)
        px[i] = cache[rgb]
    save(p, path, n, px, th, bh)
    return path, n


def pixel_box(flat, b, bold=True):
    """Wipe b['box'] in a W-wide index buffer and write b['lines'] in the game's pixel font, outlined.
    'erase' (textured art): dim the texture ('dim': index -> darker index) and turn the ink indices and their
    shadow (b['spread'] px around) into 'fill'; else the box takes its most common index."""
    import redraw
    x0, y0, x1, y1 = b['box']
    if 'erase' in b:
        r = b.get('spread', 2)
        ink_px = {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if flat[y * W + x] in b['erase']}
        gone = {(x + dx, y + dy) for x, y in ink_px for dx in range(-r, r + 1) for dy in range(-r, r + 1)}
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                v = flat[y * W + x]
                flat[y * W + x] = b['fill'] if (x, y) in gone else b['dim'].get(str(v), v)
    else:
        inside = [flat[y * W + x] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
        bg = max(set(inside), key=inside.count)
        for y in range(y0, y1 + 1):
            flat[y * W + x0:y * W + x1 + 1] = bytes([bg]) * (x1 - x0 + 1)
    for k, (t, ink) in enumerate(zip(b['lines'], b['inks'])):
        w = redraw.text_width(t, bold)
        pts = redraw.text_pixels(t, (x0 + x1 + 1 - w) // 2, b.get('top', y0) + k * b.get('lh', 12) - 3, bold)
        for x, y in {(x + dx, y + dy) for x, y in pts for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - pts:
            flat[y * W + x] = b['outline']
        for x, y in pts:
            assert x0 <= x <= x1, f'{t!r} wider than {b["box"]}'
            flat[y * W + x] = ink


CAPTIONS = SCREENS + (13,)
# 【 as the cut-in captions draw it (11 rows; the shadow is added like the letters'); 】 is its mirror
BRACKET = ['####', '###.', '##..', '##..', '#...', '#...', '#...', '##..', '##..', '###.', '####']


def caption_pic(p, item, en):
    """An Oboro combo cut-in picture with its caption baked in (white letters, grey shadow 1 px right and below,
    a 16 px row pitch). Caption pixels are filled from their neighbours; English rows go on the same rows."""
    import unicodedata
    import glyphs
    import redraw
    n = item['img']
    cols, px, th, bh = load(p, CAPTIONS, n)
    white = {i for i, c in enumerate(cols) if c == (255, 255, 255)}
    grey = {i for i, c in enumerate(cols) if c == (131, 131, 131)}
    assert white and grey, f'cut-in {n}: no caption colours'
    ink = lambda x, y: px[y * W + x] in white
    shade = lambda x, y: px[y * W + x] in grey
    # letters: white pixels with a grey right or lower neighbour, 8-grown over white/grey
    seed = {(x, y) for y in range(96, H - 1) for x in range(W - 1)
            if ink(x, y) and (shade(x + 1, y) or shade(x, y + 1))}
    gone, todo = set(seed), list(seed)
    while todo:
        x, y = todo.pop()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                q = (x + dx, y + dy)
                if q not in gone and 0 <= q[0] < W and 96 <= q[1] < H and (ink(*q) or shade(*q)):
                    gone.add(q)
                    todo.append(q)
    rows = sorted({y for _, y in seed})
    tops = [y for y in rows if y - 1 not in rows and y - 2 not in rows]
    # rows the table leaves Japanese (Marie's English) are used as they are, made half-width
    lines = [en.get(f'{k:04}') or unicodedata.normalize('NFKC', combotext_ja(p, k)).strip('| ') for k in item['recs']]
    lines = [t for t in lines if t]
    assert len(tops) == len(lines), f'cut-in {n}: {len(tops)} rows in the picture, {len(lines)} lines'
    # fill: each caption pixel takes the commonest kept index around it, growing inward
    while gone:
        nxt = {}
        for x, y in gone:
            near = [px[(y + dy) * W + x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                    if (x + dx, y + dy) not in gone and 0 <= x + dx < W and 0 <= y + dy < H]
            if near:
                nxt[(x, y)] = max(set(near), key=near.count)
        assert nxt, f'cut-in {n}: fill stuck'
        for (x, y), v in nxt.items():
            px[y * W + x] = v
        gone -= set(nxt)
    w_i, g_i = min(white), min(grey)
    for t, top in zip(lines, tops):
        tag = t.startswith('【') and t.endswith('】')
        body = glyphs.normalize(t[1:-1] if tag else t)
        width = redraw.text_width(body) + (2 * (len(BRACKET[0]) + 2) if tag else 0)
        assert width <= W - 4, f'cut-in {n}: {t!r} is {width} px'
        x = (W - width) // 2
        pts = set()
        if tag:
            pts |= {(x + c, top + r) for r, row in enumerate(BRACKET) for c, ch in enumerate(row) if ch == '#'}
            x += len(BRACKET[0]) + 2
        pts |= redraw.text_pixels(body, x, top - 1)
        if tag:
            x += redraw.text_width(body) + 2
            pts |= {(x + 3 - c, top + r) for r, row in enumerate(BRACKET) for c, ch in enumerate(row) if ch == '#'}
        for x, y in {(x + 1, y) for x, y in pts} | {(x, y + 1) for x, y in pts}:
            px[y * W + x] = g_i
        for x, y in pts:
            px[y * W + x] = w_i
    save(p, CAPTIONS, n, px, th, bh)
    return CAPTIONS, n


def combotext_ja(p, k):
    import combotext
    return combotext.decode(combotext.records(pak.read(p, combotext.TABLE))[k])


def cell_pic(p, item):
    """A picture drawn as one sprite cell (battle victory/defeat, banners): 4bpp, palette 0, leaves 1-3 of
    item['dir']. Boxes are in screen pixels (cell x + 128, y + 96); each is wiped to its most common colour."""
    import nitro
    import redraw
    base = tuple(int(x) for x in item['dir'].split('/'))
    ncer, ncgr = nitro.NCER(pak.read(p, base + (1,))), nitro.NCGR(pak.read(p, base + (2,)))
    cols = nitro.NCLR(pak.read(p, base + (3,))).colors[:16]
    for c, boxes in item['cells'].items():
        px = redraw.cell_pixels(ncer, ncgr, ncer.cells[int(c)])
        flat = bytearray(W * H)
        for (x, y), (v, _) in px.items():
            flat[(y + 96) * W + x + 128] = v
        inks = [tuple(b['ink']) if 'ink' in b else cols[ink_of(cols, flat, b['box'])] for b in boxes]
        for b, ink in zip(boxes, inks):            # inks read before any box is wiped
            x0, y0, x1, y1 = b['box']
            if 'erase' in b or b.get('pixel'):
                pixel_box(flat, b)
                continue
            inside = [flat[y * W + x] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
            bg = max(set(inside), key=inside.count)
            for y in range(y0, y1 + 1):
                flat[y * W + x0:y * W + x1 + 1] = bytes([bg]) * (x1 - x0 + 1)
            f, lh = layout(b['lines'], b.get('font', 'texgyrepagella-bold.otf'), b.get('size', 14), x1 - x0 + 1)
            mask = render(b['lines'], [(f, b.get('lh', lh))] * len(b['lines']), b['box'], top=b.get('top'),
                          gap=b.get('gap', 0), align=b.get('align', 'c'))
            paint(cols, flat, mask, ink, range(1, 16))
        val = {(x, y): flat[(y + 96) * W + x + 128] for x, y in px}
        redraw.write(ncgr, px, val, item['ja'])
    pak.write(p, base + (2,), bytes(ncgr.raw))
    return base


def map_decode(p, base, at=0, pal=None, mp=None):
    """A 256x192 tiled screen (battle help pages, the battle intro card, the schedule help panel): leaves at+0
    tiles (4bpp), at+1 (or pal) palettes (16 colours each), at+2 (or mp) a 32-wide map. Returns colours, the map,
    and per pixel its nibble and its 16-colour palette."""
    tiles, pal = pak.read(p, base + (at,)), pak.read(p, base + (at + 1 if pal is None else pal,))
    cols = [((c & 31) * 255 // 31, (c >> 5 & 31) * 255 // 31, (c >> 10 & 31) * 255 // 31)
            for c in struct.unpack(f'<{len(pal) // 2}H', pal)]
    raw = pak.read(p, base + (at + 2 if mp is None else mp,))
    tmap = list(struct.unpack(f'<{len(raw) // 2}H', raw))
    nib, pals = bytearray(W * H), bytearray(W * H)
    for i, e in enumerate(tmap[:W * H // 64]):
        t = tiles[(e & 1023) * 32:(e & 1023) * 32 + 32]
        for y in range(8):
            for x in range(8):
                sx, sy = 7 - x if e >> 10 & 1 else x, 7 - y if e >> 11 & 1 else y
                b = t[sy * 4 + sx // 2]
                k = (i // 32 * 8 + y) * W + i % 32 * 8 + x
                nib[k], pals[k] = b >> 4 if sx & 1 else b & 15, e >> 12
    return cols, tmap, nib, pals


def map_image(p, base, at=0, pal=None, mp=None):
    cols, _, nib, pals = map_decode(p, base, at, pal, mp)
    im = Image.new('RGB', (W, H))
    im.putdata([cols[(pals[k] * 16 + nib[k]) % len(cols)] for k in range(W * H)])
    return im


def whiteish(c):
    return min(c) >= 150 and max(c) - min(c) <= 70


def map_pic(p, item):
    """English on a tiled screen (map_decode). Each box: white text inside it (and its 1-px dark outline) is
    painted over with the average of the art around it, or the whole box is filled with 'fill' (an RGB), or
    ('inpaint': max channel <= N) its dark pixels are filled by diffusion from the edge (photo_pic's fill);
    'copies' [sx, sy, w, h, dx, dy] then move bits of the original (icons; dark red art pixels are left out) and
    'lines' are drawn in the game's pixel font, white with a black outline (or, with 'font', a TrueType font in
    the box's own ink). Changed pixels take the nearest colour of their tile's palette, the tiles are rebuilt."""
    import redraw
    base, at = tuple(int(x) for x in item['dir'].split('/')), item.get('at', 0)
    cols, tmap, nib, pals = map_decode(p, base, at, item.get('pal'), item.get('map'))
    orig = [cols[(pals[k] * 16 + nib[k]) % len(cols)] for k in range(W * H)]
    rgb, hole = list(orig), set()
    for b in item['boxes']:
        x0, y0, x1, y1 = b['box']
        box = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
        if b.get('clear'):                             # to colour 0 (transparent)
            for x, y in box:
                rgb[y * W + x] = None
        elif 'fill' in b:
            for x, y in box:
                rgb[y * W + x] = tuple(b['fill'])
        elif 'inpaint' in b:
            ink = {(x, y) for x, y in box if max(orig[y * W + x]) <= b['inpaint']}
            g = range(-b.get('grow', 1), b.get('grow', 1) + 1)     # grow 2+: also the light specks inside
            hole.update({(x + dx, y + dy) for x, y in ink for dx in g for dy in g} & set(box))
        elif b.get('wipe', True):
            ink = {(x, y) for x, y in box if whiteish(orig[y * W + x])}
            gone = {(x + dx, y + dy) for x, y in ink for dx in (-1, 0, 1) for dy in (-1, 0, 1)} & set(box)
            for x, y in gone:
                for r in (2, 4, 7, 12):
                    near = [orig[v * W + u] for v in range(max(0, y - r), min(H, y + r + 1))
                            for u in range(max(0, x - r), min(W, x + r + 1)) if (u, v) not in gone]
                    if len(near) >= 4:
                        break
                rgb[y * W + x] = tuple(sum(c[i] for c in near) // len(near) for i in range(3))
    if hole:
        img, mask = Image.new('RGB', (W, H)), Image.new('L', (W, H), 0)
        img.putdata(rgb)
        mask.putdata([255 if (k % W, k // W) in hole else 0 for k in range(W * H)])
        for _ in range(300):
            img.paste(img.filter(ImageFilter.BoxBlur(1)), mask=mask)
        rgb = list(img.getdata())
    for sx, sy, w, h, dx, dy in item.get('copies', []):
        for y in range(h):
            for x in range(w):
                c = orig[(sy + y) * W + sx + x]
                if not (c[1] <= 56 and c[2] <= 56 and c[0] <= 170):     # not the dark red art behind
                    rgb[(dy + y) * W + dx + x] = c
    for b in item['boxes']:
        if not b.get('lines'):
            continue
        x0, y0, x1, y1 = b['box']
        if 'font' in b:                                # e.g. the battle intro card's red brush title
            ink = max((orig[y * W + x] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)), key=sum)
            f, lh = layout(b['lines'], b['font'], b.get('size', 14), x1 - x0 + 1)
            mask = render(b['lines'], [(f, b.get('lh', lh))] * len(b['lines']), b['box'], top=b.get('top'),
                          gap=b.get('gap', 0))
            for k, a in enumerate(mask.tobytes()):
                if a:
                    rgb[k] = tuple(c * a // 255 for c in ink)
            continue
        for n, t in enumerate(b['lines']):
            w = redraw.text_width(t)
            x = b.get('x', x0) if b.get('align', 'l') == 'l' else \
                (x0 + x1 + 1 - w) // 2 if b['align'] == 'c' else x1 + 1 - w
            pts = redraw.text_pixels(t, x, b.get('top', y0) + n * b.get('lh', 12))
            assert all(x0 <= u <= x1 and y0 <= v <= y1 for u, v in pts), f'{t!r} outside {b["box"]} ({item["dir"]})'
            for u, v in {(u + du, v + dv) for u, v in pts for du in (-1, 0, 1) for dv in (-1, 0, 1)} - pts:
                rgb[v * W + u] = (0, 0, 0)
            for u, v in pts:
                rgb[v * W + u] = (248, 248, 248)
    cache = {}
    for k in range(W * H):
        if rgb[k] is None:
            nib[k] = 0
        elif rgb[k] != orig[k]:
            key = (pals[k], rgb[k])
            if key not in cache:
                cache[key] = min(range(1, 16), key=lambda i: sum(
                    (a - c) ** 2 for a, c in zip(cols[(pals[k] * 16 + i) % len(cols)], rgb[k])))
            nib[k] = cache[key]
    old = pak.read(p, base + (at,))
    tiles, index = [], {}                          # map rows 24-31 (off screen) may now point at any tile
    for i in range(W * H // 64):
        k0 = i // 32 * 8 * W + i % 32 * 8
        t = bytes(nib[k0 + y * W + x] | nib[k0 + y * W + x + 1] << 4 for y in range(8) for x in range(0, 8, 2))
        if t not in index:
            rows = [t[y * 4:y * 4 + 4] for y in range(8)]
            h = [bytes((b >> 4 | b << 4) & 255 for b in r[::-1]) for r in rows]
            for flip, rs in ((0, rows), (1, h), (2, rows[::-1]), (3, h[::-1])):   # map entry bits 10/11 h/v flip
                index.setdefault(b''.join(rs), len(tiles) | flip << 10)
            tiles.append(t)
        tmap[i] = pals[k0] << 12 | index[t]
    # 'room': tiles the VRAM slot holds past the file (checked in a VRAM dump), so the leaf may grow
    room = item.get('room', len(old) // 32)
    assert len(tiles) <= room, f'{item["dir"]}: {len(tiles)} tiles, room for {room}'
    pak.write(p, base + (at,), b''.join(tiles).ljust(len(old), b'\0'))
    mp = item.get('map', at + 2)
    pak.write(p, base + (mp,), struct.pack(f'<{len(tmap)}H', *tmap))
    return base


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
    head, title = bands[0], (bands[2][0], bands[-1][1])
    px[:] = bytes(len(px))
    # PS1 layout (D30): no romaji reading line; head just above the title (PS1 gap 26 of 240 px), the pair
    # centred on the Japanese block
    parts = []
    for text, band, font_name, size in ((item['head'], head, style['head_font'], style['head_size']),
                                         (item['title'], title, style['title_font'], style['title_size'])):
        f, lh = layout([text], font_name, size, 244)
        m = render([text], [(f, lh)], (0, band[0], W - 1, band[1]))
        box = m.getbbox()
        parts.append((m.crop((0, box[1], W, box[3])), box[3] - box[1]))
    gap = round(26 * H / 240)
    y = (head[0] + title[1] + 1 - parts[0][1] - gap - parts[1][1]) // 2
    mask = Image.new('L', (W, H), 0)
    for m, h in parts:
        mask.paste(m, (0, y))
        y += h + gap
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
LIGHT = list(range(6, 16))                          # kanji ink on the save art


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
        # PS1 look (D31): no plate; the kanji (light values 6-15 over the art's 1-5) inpainted from the row
        rows = [{'box': [1, 46, 78, 95], 'text': '', 'style': {'ink': 15, 'erase': LIGHT}},
                {'box': [1, 53, 78, 65], 'text': head}]
        ys = [[1, 72, 78, 84]] if len(title) == 1 else [[1, 67, 78, 79], [1, 80, 78, 92]]
        rows += [{'box': b, 'text': t} for b, t in zip(ys, title)]
        for g in (23 + 8 * k, 27 + 8 * k):            # tile sheets: bright, dim (15/19 = the blank plaque)
            files.append({'ncer': '0/9/26', 'ncgr': f'0/9/{g}', 'style': {'ink': 15, 'outline': 1, 'erase': LIGHT},
                          'cells': {'0': rows}})       # every card cell has the same layout as 026
    return {'files': files}


def patch(p):
    import redraw
    spec = json.loads(SPEC.read_text('utf-8'))
    redraw.apply_spec(p, save_card_spec(spec['cards']))
    done = [card(p, n, item, spec['card_style']) for n, item in enumerate(spec['cards'])]
    done += [screen(p, item, spec['poems']) for item in spec['screens']]
    done += [photo_pic(p, item) for item in spec['photos']]
    done += [ransom_pic(p, item) for item in spec['ransom']]
    done += [(cell_pic(p, item), None) for item in spec['cells']]
    import credpages
    done += [(map_pic(p, item), ('map', item.get('at', 0), item.get('pal'), item.get('map')))
             for item in spec['maps'] + credpages.items(p)]
    en = json.loads((ROOT / 'script' / 'en' / 'combo.json').read_text('utf-8'))
    done += [caption_pic(p, item, en) for item in spec['captions']]
    return done


def cell_image(p, base):
    import nitro
    e, g, c = (cls(pak.read(p, base + (k,))) for k, cls in ((1, nitro.NCER), (2, nitro.NCGR), (3, nitro.NCLR)))
    im = Image.new('RGB', (W, H))
    for cell in e.cells:
        part, x0, y0 = nitro.render_cell(cell, e, g, c)
        im.paste(part, (x0 + 128, y0 + 96), part)
    return im


def preview(out: Path):
    import build
    _, orig = build.load()
    _, p = build.load()
    done = patch(p)
    out.mkdir(parents=True, exist_ok=True)
    pairs = []
    for path, n in done:
        if n is None:
            a, b = cell_image(orig, path), cell_image(p, path)
        elif isinstance(n, tuple):
            a, b = map_image(orig, path, *n[1:]), map_image(p, path, *n[1:])
            n = 'map'
        else:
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
