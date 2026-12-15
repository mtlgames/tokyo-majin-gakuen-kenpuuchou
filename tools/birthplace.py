"""Birthplace picker (出身地) in English: the 47-prefecture grid page and the arm9 name table.

The grid page is parsed into rows of 20 UTF-16 cells; entry (row, col) is cells 5*col .. 5*col+3 (4 cells,
0x020E0CDC..), a leading `~` dropped (English entries have none: short names end in blank pairs, so the grid is
left-aligned), stored as Shift-JIS at SAVE+0x3416. 0x02060A84 maps that string back to
a prefecture number with memcmp(9) against the NUL-padded 9-byte records at 0x02167398; the number picks the
stat bonuses. So an entry is at most 4 codes (8 letters), and grid and table encode identically. The six
9-letter names fit by drawing their "shi" / "chi" as one condensed 3-letter cell (TRIPLES).
"""
import glyphs

GRID = (1, 8, 72)             # 12 rows of 4 entries, '~' = empty cell, '\n' per row
TABLE = 0x02167398
DEFAULT_LITS = (0x020E1E98, 0x020E1E9C, 0x020E1EA0)
PREFS = ('Hokkaido Aomori Iwate Miyagi Fukushima Akita Yamagata Ibaraki Chiba Tochigi Gunma Saitama Tokyo '
         'Kanagawa Shizuoka Aichi Gifu Nagano Yamanashi Niigata Toyama Ishikawa Fukui Shiga Kyoto Hyogo Osaka '
         'Nara Wakayama Mie Okayama Hiroshima Tottori Yamaguchi Shimane Tokushima Kochi Ehime Kagawa Fukuoka '
         'Oita Miyazaki Kagoshima Kumamoto Saga Nagasaki Okinawa').split()   # the game's order

# 12x12 strokes, rows 3-9 like latin.txt: s/c and h 4 px wide, i 1 px (s 0-3, h 5-8, i 10)
_H = ['#...', '#...', '###.', '#..#', '#..#', '#..#', '#..#']                    # rows 3-9
_S = ['....', '....', '.###', '#...', '.##.', '...#', '###.']
_C = ['....', '....', '.##.', '#..#', '#...', '#..#', '.##.']
_I = ['#', '.', '#', '#', '#', '#', '#']


def _triple(first):
    rows = ['.' * 12] * 3 + [a + '.' + h + '.' + i + '.' for a, h, i in zip(first, _H, _I)] + ['.' * 12] * 2
    assert len(rows) == 12 and all(len(r) == 12 for r in rows)
    return rows


TRIPLE_ROWS = {'shi': _triple(_S), 'chi': _triple(_C)}
TRIPLES = {}                  # 'shi'/'chi' -> code char, set by pin
# Saves hold the picked entry's codes and the stat bonus memcmps them with the table, so these keep the codes
# they had in build 213a824 (cp932 bytes; the letter pairs are pinned in font/name_pairs.json).
PINNED = {'  ': '9d8c', 'shi': '9dd0', 'chi': '9dd3'}
# The grid is one proportional string per row (cells = advance + 2 px font spacing, '~' 6 px), so columns drift.
# The 5th cell of a column (not stored) becomes a blank spacer that starts the next name's ink at x PITCH*col + LEFT,
# like column 0 (highlight boxes x 60*col .. +53). Spacer codes are not in saves, so they are taken fresh in pin().
# 6 px is the game's own '~'.
SPACER_PX = (0, 1, 2, 3, 4, 5, 7, 8)
SPACERS = {}                  # px -> code char, set by pin
PITCH, LEFT = 59, 4           # column 0's ink starts x 2; 63/122/181 fit the widest names and keep column 3
                              # off the scroll bar (x 234)
INK = 6                       # in columns 1-3 first ink is 6 px after the entry's first cell (fit to a 2026-12-15 shot)
# Screen default 0x020E1C68: was strh '~', lit1, lit2, lit3, 0 to obj+0xA6..0xAE. Now two literal words each hold
# two codes: ldr, strh, lsr #16, strh (x2), then the 0.
DEFAULT_CODE = 0x020E1C68
DEFAULT_OLD = bytes.fromhex('7e00a0e3b60ac7e1' '20129fe5' '20029fe5' 'b81ac7e1' 'ba0ac7e1' '18129fe5' '0000a0e3'
                            'bc1ac7e1' 'be0ac7e1')
DEFAULT_NEW = b''.join(w.to_bytes(4, 'little') for w in (
    0xE59F0228, 0xE1C70AB6, 0xE1A00820, 0xE1C70AB8,       # ldr r0,lit1; strh A6; lsr #16; strh A8
    0xE59F021C, 0xE1C70ABA, 0xE1A00820, 0xE1C70ABC,       # ldr r0,lit2; strh AA; lsr #16; strh AC
    0xE3A00000, 0xE1C70ABE))                               # mov r0,#0; strh AE


def units(name: str) -> list:
    """Name -> cell strings: letter pairs, an odd last letter padded with a space, or one shi/chi triple."""
    if len(name) == 9:
        k = next(i for i in range(0, 8, 2) if name[i:i + 3] in TRIPLE_ROWS)
        return units(name[:k]) + [name[k:k + 3]] + units(name[k + 3:])
    s = name + ' ' * (len(name) % 2)
    return [s[i:i + 2] for i in range(0, len(s), 2)]


def encode(name: str) -> bytes:
    return b''.join((TRIPLES[u] if len(u) == 3 else glyphs.pair_code(u)).encode('cp932') for u in units(name))


def pairs() -> set:
    return {u for n in PREFS for u in units(n) if len(u) == 2} | {'  '}


def entry(name: str) -> bytes:
    """The 4 cells the screen reads and stores: the name, then blank pairs."""
    return encode(name) + glyphs.pair_code('  ').encode('cp932') * (4 - len(units(name)))


def _px(u: str) -> int:
    return 12 if len(u) == 3 else sum(glyphs.LATIN[c].advance for c in u)


def _cells(name: str) -> list:
    """Advance of each cell entry(name) takes: the units, blank pairs."""
    u = units(name)
    return [_px(k) for k in u] + [12] * (4 - len(u))


def _ink(name: str) -> int:
    u = units(name)
    return sum(_px(k) + 2 for k in u) - 2 - (_px(' ') if u[-1].endswith(' ') else 0) - 1


def spacer(c: int, pen: int) -> int:
    """Spacer px before column c (c >= 1), pen = px drawn so far in the row."""
    gap = PITCH * c + LEFT - INK - pen - 2
    return min(SPACER_PX + (6,), key=lambda v: abs(v - gap))


def grid() -> bytes:
    rows = []
    for r in range(0, len(PREFS), 4):
        row, pen = b'', 0
        for c, name in enumerate(PREFS[r:r + 4]):
            if c:                                              # 5th cell of a column: a spacer
                px = spacer(c, pen)
                row += b'~' if px == 6 else SPACERS[px].encode('cp932')
                pen += px + 2
            row += entry(name)
            pen += sum(p + 2 for p in _cells(name))
        rows.append(row + b'\n')
    return b''.join(rows) + b'\0'


def table() -> bytes:
    out = b''
    for name in PREFS:
        b = entry(name).removeprefix(b'~')                 # what the screen stores
        assert len(b) <= 8, name
        out += b + b'\0' * (9 - len(b))
    return out


def pin():
    """Claim the PINNED codes; call with namehack.pin_pairs, before any text takes a pair code."""
    codes = {k: bytes.fromhex(v).decode('cp932') for k, v in PINNED.items()}
    assert set(codes.values()) <= set(glyphs.free_codes()), 'a pinned birthplace code is no longer free'
    assert not set(codes.values()) & set(glyphs.PAIRS.values()), 'a pinned birthplace code is taken'
    glyphs.PAIRS['  '] = codes['  ']
    TRIPLES.update({k: codes[k] for k in TRIPLE_ROWS})
    glyphs.TAKEN.update(TRIPLES.values())           # later pairs skip them
    used = set(glyphs.PAIRS.values()) | glyphs.TAKEN
    SPACERS.update(zip(SPACER_PX, (c for c in glyphs.free_codes() if c not in used)))
    glyphs.TAKEN.update(SPACERS.values())


def patch_pak(p):
    """Writes the grid (its pairs are drawn at run time like all pairs)."""
    import pak
    assert TRIPLES, 'birthplace.pin not called'
    old = pak.read(p, GRID)
    assert old.count(b'\n') == 12, 'birthplace grid moved'
    pak.write(p, GRID, grid())


def patch_arm9(data: bytearray):
    o = TABLE - 0x02000000
    assert bytes(data[o:o + 9]).rstrip(b'\0').decode('cp932') == '北海道', 'prefecture table moved'
    assert not set(TRIPLES.values()) & set(glyphs.PAIRS.values()), 'a later pair took a shi/chi code'
    t = table()
    assert len(t) == 47 * 9
    from namehack import log_write
    log_write(data, o, len(t), 'birthplace table')
    data[o:o + len(t)] = t
    # screen default (DEFAULT_CODE): obj+0xA6.. = the 4 codes of entry('Tokyo'), two per literal word (lit3 unused)
    a = DEFAULT_CODE - 0x02000000
    assert bytes(data[a:a + len(DEFAULT_OLD)]) == DEFAULT_OLD, 'birthplace default code moved'
    log_write(data, a, len(DEFAULT_NEW), 'birthplace default code')
    data[a:a + len(DEFAULT_NEW)] = DEFAULT_NEW
    codes = [ord(ch) for ch in entry('Tokyo').decode('cp932')]
    for addr, old, (lo, hi) in zip(DEFAULT_LITS, '東京', (codes[:2], codes[2:])):
        a = addr - 0x02000000
        assert int.from_bytes(data[a:a + 4], 'little') == ord(old), hex(addr)
        log_write(data, a, 4, 'birthplace default')
        data[a:a + 4] = (lo | hi << 16).to_bytes(4, 'little')


def font_extra() -> dict:
    """{code char: 12x12 stroke rows, or (rows, fonts, CWDH)} for font.patch_all: shi/chi cells, spacers."""
    return {**{TRIPLES[k]: rows for k, rows in TRIPLE_ROWS.items()},
            **{c: (['.' * 12] * 12, None, (0, 0, px)) for px, c in SPACERS.items()}}


if __name__ == '__main__':
    assert len(PREFS) == 47
    for n in PREFS:
        assert len(units(n)) <= 4 and ''.join(units(n)).strip() == n, n
    assert units('Kagoshima') == ['Ka', 'go', 'shi', 'ma'] and units('Yamaguchi')[-1] == 'chi'
    assert units('Iwate') == ['Iw', 'at', 'e ']
    TRIPLES.update({'shi': '鬱', 'chi': '鬲'})
    SPACERS.update(zip(SPACER_PX, '鬯鬮鬼魁魄魅魍魎'))
    for r in range(0, len(PREFS), 4):                     # columns 1-3: left edge = column 0's, off the scroll bar
        pen = sum(p + 2 for p in _cells(PREFS[r]))
        for c, name in enumerate(PREFS[r + 1:r + 4], 1):
            px = spacer(c, pen)
            x = pen + px + 2 + INK
            assert abs(x - (PITCH * c + LEFT)) <= 1 and x + _ink(name) <= 234, (name, x)
            pen += px + 2 + sum(p + 2 for p in _cells(name))
    assert len(DEFAULT_NEW) == len(DEFAULT_OLD)
    assert all(len(entry(n).decode('cp932')) == 4 for n in PREFS)
    assert all(len(r.decode('cp932')) <= 19 for r in grid().split(b'\n'))
    assert PREFS[29] == 'Mie' and table()[9 * 29:9 * 30] == encode('Mie') + glyphs.pair_code('  ').encode('cp932') * 2 + b'\0'
    print('\n'.join(TRIPLE_ROWS['shi']))
    print('ok')
