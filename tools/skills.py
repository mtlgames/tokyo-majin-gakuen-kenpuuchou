"""Technique (技) names and descriptions as text (status screen Skills tab, battle menus).

Table (3, 2, 0): 61-byte records [character][technique no.][name, 22-byte field][reading, half-width kana at +24]
(a technique no. 0 record is the character's header, no name). English names are pair codes, the reading is
blanked (the status screen draws it as furigana). Descriptions: (0, 8, 9, k), 293 leaves of plain Shift-JIS,
'\\n' after each row, 2 rows of DESC_CELLS cells under the 【属性】 line. The game maps record -> k in code;
the descriptions stand on their own, so script/en/skills.json keeps them by k: {"names": {rec: ..}, "descs": {k: ..}}.

    .venv/Scripts/python -X utf8 tools/skills.py extract   -> script/ja/skills.json
    .venv/Scripts/python -X utf8 tools/skills.py check     -> lint the English (letters, widths, rows)
"""
import json
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'skills.json', ROOT / 'script' / 'en' / 'skills.json'
TABLE, REC, NAME_AT, NAME_BYTES, READ_AT = (3, 2, 0), 61, 2, 22, 24
# same layout, names repeat across records: English by Japanese name ("others"); (3, 2, 1) formations (方陣技),
# (3, 2, 2-4) enemy techniques (battle ribbon)
OTHERS = {(3, 2, 1): 70, (3, 2, 2): 61, (3, 2, 3): 61, (3, 2, 4): 61}
DESC = (0, 8, 9)
DESC_CELLS, DESC_ROWS = 17, 2


def records(table: bytes, rec=REC) -> list:
    """Indexes of the records with a name (records 0-12 hold a single space)."""
    return [k for k in range(len(table) // rec) if table[k * rec + NAME_AT] not in b'\0 ']


def name_of(table: bytes, o: int) -> str:
    return table[o + NAME_AT:o + NAME_AT + NAME_BYTES].split(b'\0')[0].decode('cp932')


def blank_reading(table: bytearray, o: int):
    end = table.index(0, o + READ_AT)
    table[o + READ_AT:end] = bytes(end - o - READ_AT)     # no furigana over English


def name_field(text: str) -> bytes:
    b = glyphs.encode(glyphs.normalize(text))
    assert len(b) < NAME_BYTES, f'name {text!r}: {len(b) // 2} cells > {(NAME_BYTES - 1) // 2}'
    return b.ljust(NAME_BYTES, b'\0')


def desc_bytes(text: str) -> bytes:
    rows = glyphs.wrap(glyphs.normalize(text), DESC_CELLS * glyphs.FW_PX)
    assert len(rows) <= DESC_ROWS, f'{len(rows)} rows > {DESC_ROWS}: {text!r}'
    return b''.join(glyphs.encode(r) + b'\n' for r in rows) + b'\0'


def patch(p):
    if not EN.exists():
        return
    en = json.loads(EN.read_text('utf-8'))
    table = bytearray(pak.read(p, TABLE))
    for rec, name in en['names'].items():
        o = int(rec) * REC
        assert table[o + NAME_AT], f'skill record {rec} has no name'
        table[o + NAME_AT:o + NAME_AT + NAME_BYTES] = name_field(name)
        blank_reading(table, o)
    pak.write(p, TABLE, bytes(table))
    others = en.get('others', {})
    for t, rec in OTHERS.items():
        d = bytearray(pak.read(p, t))
        for k in records(d, rec):
            o = k * rec
            ja = name_of(d, o)
            if ja in others:
                d[o + NAME_AT:o + NAME_AT + NAME_BYTES] = name_field(others[ja])
                blank_reading(d, o)
        pak.write(p, t, bytes(d))
    for k, desc in en['descs'].items():
        pak.write(p, DESC + (int(k),), desc_bytes(desc))


def extract(p):
    table = pak.read(p, TABLE)
    names = {}
    for rec in records(table):
        o = rec * REC
        names[f'{rec:03}'] = {'ja': table[o + NAME_AT:o + NAME_AT + NAME_BYTES].split(b'\0')[0].decode('cp932'),
                              'reading': table[o + READ_AT:].split(b'\0')[0].decode('cp932')}
    descs = {f'{k:03}': pak.read(p, DESC + (k,)).rstrip(b'\0').decode('cp932').replace('\n', '')
             for k in range(len(pak.entry(p, DESC).data.entries))}
    others = {}
    for t, rec in OTHERS.items():
        d = pak.read(p, t)
        for k in records(d, rec):
            others.setdefault(name_of(d, k * rec), d[k * rec + READ_AT:].split(b'\0')[0].decode('cp932'))
    JA.write_text(json.dumps({'names': names, 'descs': descs, 'others': others}, ensure_ascii=False, indent=1) + '\n',
                  'utf-8')
    print(len(names), 'names,', len(descs), 'descs,', len(others), 'others ->', JA)


def check() -> int:
    if not EN.exists():
        print('no', EN)
        return 0
    en = json.loads(EN.read_text('utf-8'))
    ja = json.loads(JA.read_text('utf-8'))
    errs = 0
    jobs = [(f'name {k}', name_field, v) for k, v in en['names'].items()]
    jobs += [(f'desc {k}', desc_bytes, v) for k, v in en['descs'].items()]
    jobs += [(f'other {k}', name_field, v) for k, v in en.get('others', {}).items()]
    for where, f, arg in jobs:
        try:
            f(arg)
        except (AssertionError, ValueError, KeyError) as e:
            errs += 1
            print(f'{where}: {e}')
    for part in ('names', 'descs', 'others'):
        missing = set(ja.get(part, {})) - set(en.get(part, {}))
        if missing:
            errs += 1
            print(f'{part}: {len(missing)} without English, e.g. {sorted(missing)[:5]}')
    print('ok' if not errs else f'{errs} errors')
    return errs


if __name__ == '__main__':
    if sys.argv[1] == 'extract':
        import build
        extract(build.load()[1])
    else:
        sys.exit(1 if check() else 0)
