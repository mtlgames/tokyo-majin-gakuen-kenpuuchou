"""Birthplace picker (出身地) in English: the 47-prefecture grid page and the arm9 name table.

The grid page is parsed into rows of 20 UTF-16 cells; entry (row, col) is cells 5*col .. 5*col+3 (4 cells,
0x020E0CDC..), a leading `~` dropped, stored as Shift-JIS at SAVE+0x3416. 0x02060A84 maps that string back to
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
    """The 4 cells the screen reads (one leading `~` is dropped, anything else is stored): 4-cell names fill
    them, 3-cell names follow a `~` as in the Japanese, 2-cell names also get a blank pair."""
    n = len(units(name))
    return (b'~' if n < 4 else b'') + encode(name) + glyphs.pair_code('  ').encode('cp932') * (3 - n if n < 3 else 0)


def grid() -> bytes:
    rows = []
    for r in range(0, len(PREFS), 4):
        rows.append(b'~'.join(entry(name) for name in PREFS[r:r + 4]) + b'\n')    # 5th cell of a column: '~'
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
    # screen default (0x020E1C68..): obj+0xA6.. = '~' 東 京 都 from three literal-pool words
    for addr, old, ch in zip(DEFAULT_LITS, '東京都', entry('Tokyo').decode('cp932')[1:]):
        a = addr - 0x02000000
        assert int.from_bytes(data[a:a + 4], 'little') == ord(old), hex(addr)
        log_write(data, a, 4, 'birthplace default')
        data[a:a + 4] = ord(ch).to_bytes(4, 'little')


def font_extra() -> dict:
    """{code char: 12x12 stroke rows} for font.patch_all: the shi/chi cells."""
    return {TRIPLES[k]: rows for k, rows in TRIPLE_ROWS.items()}


if __name__ == '__main__':
    assert len(PREFS) == 47
    for n in PREFS:
        assert len(units(n)) <= 4 and ''.join(units(n)).strip() == n, n
    assert units('Kagoshima') == ['Ka', 'go', 'shi', 'ma'] and units('Yamaguchi')[-1] == 'chi'
    assert units('Iwate') == ['Iw', 'at', 'e ']
    TRIPLES.update({'shi': '鬱', 'chi': '鬲'})
    assert all(len(entry(n).decode('cp932')) == 4 for n in PREFS)
    assert all(len(r.decode('cp932')) <= 19 for r in grid().split(b'\n'))
    assert PREFS[29] == 'Mie' and table()[9 * 29:9 * 30] == encode('Mie') + glyphs.pair_code('  ').encode('cp932') + b'\0' * 3
    print('\n'.join(TRIPLE_ROWS['shi']))
    print('ok')
