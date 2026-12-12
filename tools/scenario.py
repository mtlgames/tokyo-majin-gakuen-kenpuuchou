r"""Scenario scripts: PAK (1,10) leaves without NUL bytes (106 files). Shift-JIS, CRLF lines.

Dialogue:  '[ speaker ]row1r' CRLF '<full-width-space indent>row2wc'
  a row ending in 'r' continues on the next line; the message ends with wc / wc_ / wNc.
Narration: a line starting with a non-ASCII char and no tag.  Caption: 'fi<text>foc'.
Inline codes: l<base>(<reading>) ruby; pm / pn / pa / prNN name variables.
Some lines end in '\r\r\n'; that extra '\r' is kept as Message.eol.
"""
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import glyphs
import pak

SCRIPTS = (1, 10)
ROW_PX = 21 * glyphs.FW_PX     # widest Japanese row is 21 full-width columns, tag included
MAX_ROWS = 2                   # box shows 2 rows; a 3rd scrolls the first away (spike, 2026-10-08)
MAX_PAGES = 3                  # longer English goes on extra pages (D17); 3 x 2 rows
CAPTION_PX = 14 * glyphs.FW_PX # caption box (caption.py): longest Japanese caption is 14 cells
TAG_EXTRA_PX = 24              # '[ ' and ' ]' as half-width ASCII; confirmed in the Task 7 spike
FW_SPACE = '　'
CENTRE = '♀'                   # starts boxless narration (s138 etc.); the Japanese centres rows in 20 cells
CENTRE_PX = 20 * glyphs.FW_PX
TAG = re.compile(r'\[ (.*?) \]')
END = re.compile(r'(wc_?|w\d+c|w|c)$')       # bare w / c also occur (rare)
RUBY = re.compile(r'l([^(]+)\(([^)]*)\)')
VAR = re.compile(r'pr\d+|pm|pn|pa')


@dataclass
class Message:
    id: str
    kind: str           # dialog | narration | caption
    first: int          # line range [first, last]
    last: int
    speaker: str | None
    text: str
    end: str            # terminator code of the last row
    eol: str            # '\r' if the last line ended in '\r\r\n'


def _display(s):
    return VAR.sub(lambda m: '{%s}' % m.group(0), RUBY.sub(r'\1《\2》', s))


def _lines(data):
    out = []
    for b in data.split(b'\r\n'):
        eol = '\r' if b.endswith(b'\r') else ''
        try:
            out.append((b[:len(b) - len(eol)].decode('cp932'), eol))
        except UnicodeDecodeError:
            out.append((None, eol))
    return out


def parse(data: bytes, sid: str) -> list:
    lines = _lines(data)
    msgs = []
    i = 0
    while i < len(lines):
        s, eol = lines[i]
        mid = f'{sid}-{len(msgs) + 1:04d}'
        if s and s.startswith('fi') and s.endswith('foc') and not s.isascii():
            msgs.append(Message(mid, 'caption', i, i, None, _display(s[2:-3]), '', eol))
        elif s and (s.startswith('[ ') or s[0] > '\x7f'):
            tag = TAG.match(s)
            rows = [s[tag.end():] if tag else s]
            first = i
            while rows[-1].endswith('r') and i + 1 < len(lines) and lines[i + 1][0] is not None:
                rows[-1] = rows[-1][:-1]
                i += 1
                rows.append(lines[i][0].lstrip(FW_SPACE))
            e = END.search(rows[-1])
            end = e.group(0) if e else ''
            rows[-1] = rows[-1][:len(rows[-1]) - len(end)]
            msgs.append(Message(mid, 'dialog' if tag else 'narration', first, i,
                                tag.group(1) if tag else None, '\n'.join(map(_display, rows)),
                                end, lines[i][1]))
        i += 1
    return msgs


def balanced_wrap(text: str, max_px: int) -> list:
    """glyphs.wrap at the narrowest width that keeps the row count, so no row or extra page holds a lone word
    (tour vqa 2026-12-01). Greedy wrap rows only grow as the width shrinks, so binary search."""
    rows = glyphs.wrap(text, max_px)
    lo, hi = 1, max_px
    while lo < hi:
        mid = (lo + hi) // 2
        try:
            ok = len(glyphs.wrap(text, mid)) == len(rows)
        except ValueError:      # a word wider than mid
            ok = False
        lo, hi = (lo, mid) if ok else (mid + 1, hi)
    return glyphs.wrap(text, hi) if len(rows) > 1 else rows


SENTENCE_END = re.compile(r'[.!?…~―—」』）)"”\']$')
CLAUSE_END = re.compile(r'[,;:、]$')
# weakest page break: before one of these, unless the page would end on a GLUE word ("next to | us")
STARTERS = set('and but or so because since if when while though although until unless where who which that '
               'to for with without in on at from about into like as after before than then just even'.split())
GLUE = set("a an the my your his her its our their this that these those to of for with in on at from by "
           "about into and but or i i'm i'll i'd i've you'll we'll it's he's she's not no very so too".split())


def paged_wrap(text: str, max_px: int) -> list:
    """balanced_wrap, but a line on extra pages (D17) breaks each page after a sentence or clause end, so no
    phrase runs over a page break (tour vqa 2026-12-06). Same page count; a page that ends a sentence early gets a
    blank second row (the encoder counts rows). Explicit '\\n' rows, or no such break, keep balanced_wrap."""
    rows = balanced_wrap(text, max_px)
    if len(rows) <= MAX_ROWS or '\n' in text:
        return rows
    words = glyphs.normalize(text).split()
    best = None

    def score(end):     # page ends after words[end - 1]
        w, nxt = words[end - 1], words[end].lower()
        if SENTENCE_END.search(w):
            return 3
        if CLAUSE_END.search(w):
            return 2
        return 1 if nxt in STARTERS and w.lower() not in GLUE else 0

    def fill(start, left, chunks, scores):
        nonlocal best
        if left == 1:
            r = balanced_wrap(' '.join(words[start:]), max_px)
            if len(r) <= MAX_ROWS and (len(words) - start > 1 or scores[-1] == 3):  # "school, | right?" alone: no
                rows = [row for c in chunks + [r] for row in c]
                key = (min(scores), -sum(' ' not in row and row != '' for row in rows), sum(scores),
                       -rows.count(''))
                if best is None or key > best[0]:
                    best = key, rows
            return
        for end in range(start + 1, len(words)):
            if score(end):
                r = balanced_wrap(' '.join(words[start:end]), max_px)
                if len(r) > MAX_ROWS:
                    break               # chunks only grow from here
                if len(r) < MAX_ROWS and score(end) < 2:
                    continue            # a short page only at a sentence/clause end ("If" | ...: no)
                # a 1-row page gets a blank row: the encoder closes a page every MAX_ROWS rows
                fill(end, left - 1, chunks + [r + [''] * (MAX_ROWS - len(r))], scores + [score(end)])

    fill(0, -(-len(rows) // MAX_ROWS), [], [])
    return best[1] if best else rows


def tag_width(m: Message, speakers: dict) -> int:
    # an odd name ends on a 6 px PAD cell: row 2 gets the same half cell (' ' + PAD) to stay aligned
    return TAG_EXTRA_PX + glyphs.FW_PX // 2 * len(glyphs.normalize(speakers[m.speaker])) if m.kind == 'dialog' else 0


def wrap_rows(m: Message, en: str, tag_px: int) -> list:
    centred = m.text.startswith(CENTRE)
    w = CENTRE_PX - 2 * glyphs.FW_PX if centred else ROW_PX - tag_px
    try:
        rows = paged_wrap(en, w)   # JP rows <= 18 cells
    except ValueError as e:
        raise ValueError(f'{m.id}: {e}') from None

    def hides_letter(rs):   # the page's advance cursor covers the right half of a full row's last cell (kp1 ch16)
        return any(glyphs.width(r) == w and r[-1:].isalnum() and len(r) % 2 == 0 and not glyphs.TOKEN.search(r)
                   for k, r in enumerate(rs) if k % MAX_ROWS == MAX_ROWS - 1 or k == len(rs) - 1)
    if not centred and hides_letter(rows):
        try:
            alt = paged_wrap(en, w - glyphs.FW_PX)
        except ValueError:
            alt = []
        pages_ok = len(alt) <= MAX_ROWS * MAX_PAGES and (len(alt) <= MAX_ROWS or re.fullmatch(r'wc_?|w\d+c', m.end))
        if alt and pages_ok and not hides_letter(alt):
            rows = alt
    return rows


def encode(m: Message, en: str, speakers: dict) -> list:
    if m.kind == 'caption':
        if glyphs.width(en) > CAPTION_PX:
            raise ValueError(f'{m.id}: caption is {glyphs.width(en) // glyphs.FW_PX} cells, column holds '
                             f'{CAPTION_PX // glyphs.FW_PX}')
        return [b'fi' + glyphs.encode(en) + b'foc' + m.eol.encode()]
    tag, indent = b'', b''
    tag_px = 0
    if m.kind == 'dialog':
        name = speakers[m.speaker]
        tag = b'[ ' + glyphs.encode(name) + b' ]'
        tag_px = tag_width(m, speakers)
        indent = (FW_SPACE * (tag_px // glyphs.FW_PX)).encode('cp932')
        if tag_px % glyphs.FW_PX:
            indent += glyphs.pair_code(' ' + glyphs.PAD).encode('cp932')
    centred = m.text.startswith(CENTRE)
    rows = wrap_rows(m, en, tag_px)
    if len(rows) > MAX_ROWS * MAX_PAGES:
        raise ValueError(f'{m.id}: needs {len(rows)} rows, {MAX_PAGES} pages hold {MAX_ROWS * MAX_PAGES}')
    if len(rows) > MAX_ROWS and not re.fullmatch(r'wc_?|w\d+c', m.end):
        raise ValueError(f'{m.id}: needs {len(rows)} rows, box holds {MAX_ROWS} (end {m.end!r} cannot page)')
    page_end = m.end.encode() if re.fullmatch(r'w\d+c', m.end) else b'wc'    # timed pages keep their timer
    out = []
    for k, row in enumerate(rows):
        # extra page (D17): each 2 rows close with wc and the next page starts a new message with the same tag
        head = tag if k % MAX_ROWS == 0 else indent
        if centred:     # boxless narration: ♀ (no width) opens each page, full-width spaces centre each row
            pad = FW_SPACE * ((CENTRE_PX - glyphs.width(row)) // 2 // glyphs.FW_PX)
            head = ((CENTRE if k % MAX_ROWS == 0 else '') + pad).encode('cp932')
        last = k == len(rows) - 1
        tail = (m.end + m.eol).encode() if last else page_end if k % MAX_ROWS == MAX_ROWS - 1 else b'r'
        out.append(head + glyphs.encode(row) + tail)
    return out


def insert(data: bytes, sid: str, en: dict, speakers: dict) -> bytes:
    lines = data.split(b'\r\n')
    for m in reversed(parse(data, sid)):
        if m.id in en:
            lines[m.first:m.last + 1] = encode(m, en[m.id], speakers)
    return b'\r\n'.join(lines)


def scripts(p):
    for path, _ in pak.leaves(p):
        if path[:2] == SCRIPTS and len(path) == 3:
            data = pak.read(p, path)
            if b'\0' not in data:                 # odd leaves are NUL-heavy flow bytecode
                yield path, f's{path[2]:03d}', data


def insert_all(p, text_dir: Path, speakers: dict):
    for path, sid, data in scripts(p):
        f = text_dir / 'en' / f'{sid}.json'
        if f.exists():
            pak.write(p, path, insert(data, sid, json.loads(f.read_text('utf-8')), speakers))


def _cli():
    import build
    _, p = build.load()
    if sys.argv[1] == 'extract':
        out = build.ROOT / 'script' / 'ja'
        out.mkdir(parents=True, exist_ok=True)
        for _, sid, data in scripts(p):
            msgs = [asdict(m) for m in parse(data, sid)]
            (out / f'{sid}.json').write_text(json.dumps(msgs, ensure_ascii=False, indent=1), 'utf-8')
        print('wrote', out)
    elif sys.argv[1] == 'speakers':
        sid = sys.argv[2]
        data = next(d for _, s, d in scripts(p) if s == sid)
        names = {}
        for m in parse(data, sid):
            if m.speaker:
                names[m.speaker] = names.get(m.speaker, 0) + 1
        for n, c in sorted(names.items(), key=lambda kv: -kv[1]):
            print(c, n)


if __name__ == '__main__':
    _cli()
