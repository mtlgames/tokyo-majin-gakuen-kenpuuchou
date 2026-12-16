"""English text -> game bytes, widths and word wrap.

The dialogue renderer steps a fixed 12 px per character, so English is drawn as letter pairs:
each pair gets its own 12x12 glyph (two 6 px letters, see font.py) under a code point borrowed
from the JIS level-2 kanji block. Pairs are assigned codes on first use (PAIRS), skipping codes
the game's fonts already use (RESERVED, set by the build from the ROM).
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
PR_PX = 7 * FW_PX                                              # a {prNN} not in PR_LETTERS
# {prNN} = character NN's address form for the player, picked by affinity (builder 0x0207A0EC, namehack.FORMS):
# letters of its longest form, a name counted as 8 letters like NAME_PX ("%s-senpai" = 8 + 7). Folded with the
# name into pair cells, so a form takes ceil(letters / 2) cells.
PR_LETTERS = {0: 8, 1: 12, 2: 8, 3: 12, 4: 12, 5: 12, 6: 12, 7: 14, 8: 8, 9: 12, 10: 8, 11: 12, 12: 13, 13: 9,
              14: 13, 15: 8, 16: 12, 17: 15, 18: 12, 19: 8, 20: 12, 21: 8, 22: 12, 23: 13, 24: 12, 26: 12, 27: 12,
              28: 8, 29: 8, 32: 8, 34: 12, 35: 8, 36: 8, 37: 8}
NAME_PX.update({f'pr{n:02d}': FW_PX * -(-k // 2) for n, k in PR_LETTERS.items()})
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
        out[chr(int(code, 16))] = Glyph(rows, int(adv))
        i += 13
    return out


def _kanji_pool():
    """Two-byte codes the game's SJIS->Unicode table (full cp932, arm9 0x1695C0) converts:
    user-defined area first (private use, no font has it), then IBM/NEC extension kanji,
    then JIS level-2 kanji. RESERVED filters out codes the fonts already use."""
    ranges = [(0xF040, 0xF9FC), (0xED40, 0xEEFC), (0xFA40, 0xFC4B), (0x989F, 0xEAA4)]
    pool = []
    for lo, hi in ranges:
        for code in range(lo, hi + 1):
            lead, trail = code >> 8, code & 0xFF
            if 0xA0 <= lead <= 0xDF or not (0x40 <= trail <= 0xFC) or trail == 0x7F:
                continue                                  # 1-byte katakana leads / invalid trails
            try:
                ch = bytes([lead, trail]).decode('cp932')
            except UnicodeDecodeError:
                continue
            if len(ch) == 1 and ch not in pool:
                pool.append(ch)
    return pool


LATIN = load_latin() if LATIN_TXT.exists() else {}
POOL = _kanji_pool()            # user-defined area, NEC/IBM extension and JIS level-2 kanji (see _kanji_pool)
RESERVED = set()                # code points the ROM's fonts already map; never reused
PAIRS = {}                      # 'ab' -> borrowed kanji char, in order of first use
PAD = ' '                  # empty half of a one-letter cell (= namehack.BLANK): the find hook gives it 0 px advance

SPARE = []                      # font kanji no Japanese text uses (build.spare_codes); the find hook checks pairs
                                # before the font, so they can be pair codes; used only once POOL runs short
KEEP_FREE = 64                  # last free POOL codes stay for namehack's scratch glyphs (= namehack.SCRATCH)


TAKEN = set()                   # codes claimed outside PAIRS (birthplace shi/chi triples)


def reset():
    PAIRS.clear()
    TAKEN.clear()


def free_codes():
    """Pair codes in allocation order: POOL, then SPARE, then the last KEEP_FREE pool codes."""
    free = [c for c in POOL if ord(c) not in RESERVED]
    return free[:-KEEP_FREE] + SPARE + free[-KEEP_FREE:]


def pair_code(pair: str) -> str:
    if pair not in PAIRS:
        used = set(PAIRS.values()) | TAKEN
        PAIRS[pair] = next(c for c in free_codes() if c not in used)   # same codes as before until the pool runs short
    return PAIRS[pair]


def normalize(text: str) -> str:
    return text.translate(NORMALIZE)


def _segments(text):
    """Yield (token, None) or (None, literal) parts of normalized text."""
    for part in _SPLIT.split(normalize(text)):
        m = TOKEN.fullmatch(part)
        if m:
            yield m.group(1), None
        elif part:
            bad = [c for c in part if c not in LATIN]
            if bad:
                raise ValueError(f'unsupported character {bad[0]!r}')
            yield None, part


def encode(text: str) -> bytes:
    out = bytearray()
    for tok, lit in _segments(text):
        if tok:
            out += tok.encode('ascii')
            continue
        lit += PAD * (len(lit) % 2)
        for i in range(0, len(lit), 2):
            out += pair_code(lit[i:i + 2]).encode('cp932')
    return bytes(out)


def width(text: str) -> int:
    return sum(NAME_PX.get(tok, PR_PX) if tok else FW_PX * ((len(lit) + 1) // 2)
               for tok, lit in _segments(text))


def wrap(text: str, max_px: int) -> list:
    rows = []
    for para in normalize(text).split('\n'):
        row = ''
        for word in para.split():
            cand = f'{row} {word}' if row else word
            if width(cand) <= max_px:
                row = cand
                continue
            if not row or width(word) > max_px:
                raise ValueError(f'word too wide for row: {word!r}')
            rows.append(row)
            row = word
        rows.append(row)
    return rows
