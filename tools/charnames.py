"""Unit names (party cards, status panel, battle): PAK (3, 3, 0) roster (26 characters) and (3, 3, 1) battle units
(740), both arrays of 93-byte records: +1 surname, +7 given name (6-byte Shift-JIS fields, NUL padded), +13/+19
half-width katakana readings (furigana), +25 nickname (12 bytes).

English in script/en/units.json {"fields": {ja: en}, "nicks": {ja: en}}. Western-order names (アラン蔵人, マリィクレア)
store the given name in the surname field, so their English is swapped: the game shows given first (D13). A name field whose English fits in 6
bytes (3 pair cells) is written as is; a longer one gets a marker code that namehack's conv_hook expands from the
ITCM string table `itcm_data()`. The player's record (roster 0) gets the profile name markers. Readings are
cleared (English has no furigana).

    .venv/Scripts/python -X utf8 tools/charnames.py extract   -> script/ja/units.json
    .venv/Scripts/python -X utf8 tools/charnames.py check
"""
import json
import struct
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'units.json', ROOT / 'script' / 'en' / 'units.json'
TABLES = ((3, 3, 0), (3, 3, 1))
REC, SUR, GIV, READ, NICK = 93, 1, 7, 13, 25
FIELD, NICK_BYTES = 6, 12
MARKS = {}                      # English field text -> marker char (set by pick_marks)
_FIELDS = {}                    # ja -> en, filled by pick_marks()


def records(p):
    for t in TABLES:
        d = pak.read(p, t)
        assert len(d) % REC == 0, t
        for k in range(len(d) // REC):
            yield t, k, d[k * REC:(k + 1) * REC]


def text(b: bytes) -> str:
    return b.split(b'\0')[0].decode('cp932')


def load():
    return json.loads(EN.read_text('utf-8'))


def pick_marks() -> set:
    """Marker codes for the long names, from the far end of the code pool (pairs fill it from the front), so
    new text doesn't move them. Call before any pair is assigned; returns their code points for glyphs.RESERVED."""
    _FIELDS.update(load()['fields'])
    free = (c for c in reversed(glyphs.POOL) if ord(c) not in glyphs.RESERVED)
    MARKS.update({e: next(free) for e in long_names()})
    return {ord(c) for c in MARKS.values()}


def prepare():
    """Encode every English name once (assigns its pairs before the scratch codes are reserved)."""
    en = load()
    for s in list(en['fields'].values()) + list(en['nicks'].values()):
        glyphs.encode(s)


def long_names() -> list:
    return sorted({e for e in _FIELDS.values() if (len(glyphs.normalize(e)) + 1) // 2 * 2 > FIELD})


def field_bytes(ja: str, player_mark: str | None) -> bytes:
    if player_mark:
        return player_mark.encode('cp932').ljust(FIELD, b'\0')
    if not ja.strip():                  # blank (' ' for enemies without a given name): namehack's panel_name tests it
        return ja.encode('cp932').ljust(FIELD, b'\0')
    en = _FIELDS[ja]
    b = glyphs.encode(en)
    return (b if len(b) <= FIELD else MARKS[en].encode('cp932')).ljust(FIELD, b'\0')


def patch_pak(p, player_marks: dict):
    """player_marks: 'sur'/'giv' -> the profile marker chars. Needs pick_marks() and prepare() first."""
    assert MARKS, 'charnames.pick_marks() not called'
    nicks = load()['nicks']
    out = {t: bytearray(pak.read(p, t)) for t in TABLES}
    for t, k, rec in records(p):
        o = k * REC
        player = t == TABLES[0] and k == 0
        for off, key in ((SUR, 'sur'), (GIV, 'giv')):
            out[t][o + off:o + off + FIELD] = field_bytes(text(rec[off:off + FIELD]), player_marks[key] if player else None)
        out[t][o + READ:o + NICK] = bytes(NICK - READ)
        nick = text(rec[NICK:NICK + NICK_BYTES])
        if nick.strip():
            b = glyphs.encode(nicks[nick])
            assert len(b) <= NICK_BYTES, (nick, nicks[nick])
            out[t][o + NICK:o + NICK + NICK_BYTES] = b.ljust(NICK_BYTES, b'\0')
    for t, d in out.items():
        pak.write(p, t, bytes(d))


def itcm_data() -> tuple[bytes, bytes]:
    """(marker table: u16 code, u16 offset into the strings; 0-terminated, strings: pair codes + NUL)."""
    table, strings = b'', b''
    for en, mark in MARKS.items():
        table += struct.pack('<HH', int.from_bytes(mark.encode('cp932'), 'big'), len(strings))
        strings += glyphs.encode(en) + b'\0'
    return table + bytes(4), strings


def extract(p):
    fields, nicks = {}, {}
    for _, _, rec in records(p):
        for off in (SUR, GIV):
            s = text(rec[off:off + FIELD])
            if s:
                fields[s] = ''
        s = text(rec[NICK:NICK + NICK_BYTES])
        if s.strip():
            nicks[s] = ''
    JA.write_text(json.dumps({'fields': fields, 'nicks': nicks}, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(fields), 'fields,', len(nicks), 'nicknames ->', JA)


def check() -> int:
    ja, en = json.loads(JA.read_text('utf-8')), load()
    errs = 0
    for kind in ('fields', 'nicks'):
        for k in ja[kind]:
            v = en[kind].get(k)
            try:
                assert v, 'missing'
                b = glyphs.encode(v)
                assert kind == 'fields' or len(b) <= NICK_BYTES, f'{len(b) // 2} cells > {NICK_BYTES // 2}'
                assert len(b) <= 24, f'{len(b) // 2} cells: too long'
            except (AssertionError, ValueError) as e:
                errs += 1
                print(f'{kind} {k}: {e}')
    print('ok' if not errs else f'{errs} errors')
    return errs


if __name__ == '__main__':
    if sys.argv[1] == 'extract':
        import build
        extract(build.load()[1])
    else:
        sys.exit(1 if check() else 0)
