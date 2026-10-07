"""English text -> game bytes, widths and word wrap.

Latin letters are stored as standard full-width code points (U+FF01-FF5E plus a few symbols),
which the engine already converts from Shift-JIS; font.py draws proportional glyphs for them.
Lowercase ASCII inside a script text line is a control code, so it is only emitted for name tokens.
"""
import re
from dataclasses import dataclass
from pathlib import Path

LATIN_TXT = Path(__file__).resolve().parent.parent / 'font' / 'latin.txt'
FW_PX = 12
TOKEN = re.compile(r'\{(pr\d+|pm|pn|pa)\}')
_SPLIT = re.compile(r'(\{(?:pr\d+|pm|pn|pa)\})')
NAME_PX = {'pm': 4 * FW_PX, 'pn': 4 * FW_PX, 'pa': 4 * FW_PX}  # ponytail: assumes names <= 4 chars
PR_PX = 7 * FW_PX                                              # ponytail: longest cast name is 7 chars
SPECIAL = {' ': '＿', '-': '‐', "'": '’', '"': '”'}
UNSUPPORTED = set('~\\_')       # ~ \ map differently between SJIS tables; _ shares U+FF3F with space
NORMALIZE = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '—': '--', '–': '-',
                           '…': '...', ' ': ' '})


@dataclass
class Glyph:
    rows: list
    advance: int


def load_latin(path=LATIN_TXT) -> dict:
    out = {}
    lines = path.read_text().splitlines()
    i = 0
    while i < len(lines):
        if not lines[i].startswith('='):
            i += 1
            continue
        code, adv = lines[i][1:].split()
        rows = lines[i + 1:i + 13]
        if len(rows) != 12 or len({len(r) for r in rows}) != 1 or len(rows[0]) > 11:
            raise ValueError(f'latin.txt: bad glyph {code}')
        if chr(int(code, 16)) not in UNSUPPORTED:
            out[chr(int(code, 16))] = Glyph(rows, int(adv))
        i += 13
    return out


LATIN = load_latin() if LATIN_TXT.exists() else {}


def normalize(text: str) -> str:
    return text.translate(NORMALIZE)


def game_char(c: str) -> str:
    if c in SPECIAL:
        return SPECIAL[c]
    if '!' <= c <= '}' and c not in UNSUPPORTED:
        return chr(0xFF00 + ord(c) - 0x20)
    raise ValueError(f'unsupported character {c!r}')


def encode(text: str) -> bytes:
    out = bytearray()
    for part in _SPLIT.split(normalize(text)):
        m = TOKEN.fullmatch(part)
        out += m.group(1).encode('ascii') if m else ''.join(map(game_char, part)).encode('cp932')
    return bytes(out)


def width(text: str, table=None) -> int:
    table = table or LATIN
    px = 0
    for part in _SPLIT.split(normalize(text)):
        m = TOKEN.fullmatch(part)
        if m:
            px += NAME_PX.get(m.group(1), PR_PX)
            continue
        for c in part:
            if c not in table:
                raise ValueError(f'unsupported character {c!r}')
            px += table[c].advance
    return px


def wrap(text: str, max_px: int, table=None) -> list:
    rows = []
    for para in normalize(text).split('\n'):
        row = ''
        for word in para.split():
            cand = f'{row} {word}' if row else word
            if width(cand, table) <= max_px:
                row = cand
                continue
            if not row or width(word, table) > max_px:
                raise ValueError(f'word too wide for row: {word!r}')
            rows.append(row)
            row = word
        rows.append(row)
    return rows
