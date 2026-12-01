"""Item names and descriptions as text (lists, shop and equipment screens; item-get popups are the card pictures
of itemcards.py).

Equipment: names in the item table (3, 4, 0) (60-byte records), descriptions in (0, 6, 230, n, 4); English from
script/en/items.json (the item cards' text; optional "short" = the table name when "name" is too long).
Goods (consumables, key items, newspapers): table (3, 6, 0) (56-byte records, empty records have no name), and
descriptions (0, 6, 229, k, 4). The game maps record -> k in code (two nameless records and a ダミー own
descriptions too), so script/en/goods.json keeps them apart: {"names": {"record": ..}, "descs": {"k": ..}}.
A name is a NUL-terminated 22-byte field (so 10 pair cells); a description is rows of DESC_CELLS cells, CRLF
between rows (Japanese: up to 3 rows of 17).

    .venv/Scripts/python -X utf8 tools/itemtext.py extract   -> script/ja/goods.json
    .venv/Scripts/python -X utf8 tools/itemtext.py check     -> lint the English (letters, widths, rows)
"""
import json
import re
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
ITEMS_EN = ROOT / 'script' / 'en' / 'items.json'
GOODS_JA, GOODS_EN = ROOT / 'script' / 'ja' / 'goods.json', ROOT / 'script' / 'en' / 'goods.json'
EQUIP, EQUIP_DESC = (3, 4, 0), (0, 6, 230)
GOODS, GOODS_REC, GOODS_DESC = (3, 6, 0), 56, (0, 6, 229)
NAME_BYTES = 22
# Shop/inventory item objects (0x70 bytes, vtable 0x02175164) strcpy the name into a 17-byte field at +0xC and the
# kana reading over +0x1D after it, and the shop list's name column ends at the price: 8 cells.
LIST_BYTES = 16
DESC_CELLS, DESC_ROWS = 17, 3
LEAD = ' '                          # hair space, 1 px blank (font/latin.txt)
_NAME = re.compile(rb'(?<=\x00)[\x81-\x9f\xe0-\xfc][\x40-\xfc]')


def equip_names(table: bytes) -> list:
    """Offsets of the 283 equipment names (same rule as itemcards.extract)."""
    out = []
    for m in re.finditer(rb'(?:[\x81-\x9f\xe0-\xfc][\x40-\xfc]|[\x21-\x7e])+(?=\x00)', table):
        if len(m.group()) >= 4 and m.group()[0] >= 0x81:
            out.append(m.start())
    assert len(out) == 283, len(out)
    return out


def goods_records(table: bytes) -> list:
    """Record indexes with a name, in order."""
    return [k for k in range(len(table) // GOODS_REC) if table[k * GOODS_REC]]


def goods_desc(table: bytes, rec: int) -> int:
    """Description index of a named goods record: its rank, plus the nameless records 101/102 and the ダミー
    (between 133 and 141) that own descriptions (matched by content)."""
    rank = goods_records(table).index(rec)
    return rank + (rec > 100) * 2 + (rec > 133)


def name_field(text: str) -> bytes:
    b = glyphs.encode(LEAD + text)            # Info and drop cards draw the name at screen x 0: start 1 px in
    if len(b) > LIST_BYTES:
        b = glyphs.encode(text)
    assert len(b) <= LIST_BYTES, f'name {text!r}: {len(b) // 2} cells > {LIST_BYTES // 2}'
    return b.ljust(NAME_BYTES, b'\0')


def desc_bytes(text: str) -> bytes:
    rows = glyphs.wrap(text, DESC_CELLS * glyphs.FW_PX)
    assert len(rows) <= DESC_ROWS, f'{len(rows)} rows > {DESC_ROWS}: {text!r}'
    return b'\r\n'.join(glyphs.encode(r) for r in rows) + b'\0'


def table_name(v: dict) -> str:
    return v.get('short') or v['name']


ITEMS_TEXT = ROOT / 'script' / 'en' / 'items_text.json'      # shorter text descs where the card's needs 4 rows
_TEXT = json.loads(ITEMS_TEXT.read_text('utf-8')) if ITEMS_TEXT.exists() else {}


def table_desc(k: str, v: dict) -> str:
    """Text description (Status > Equip > Y Info card, 3 rows of 17 cells)."""
    return _TEXT.get(k) or v['desc'].replace('\n', ' ')


def patch(p):
    table = bytearray(pak.read(p, EQUIP))
    items = json.loads(ITEMS_EN.read_text('utf-8'))
    for n, off in enumerate(equip_names(bytes(table))):
        v = items[f'{n:03}']
        table[off:off + NAME_BYTES] = name_field(table_name(v))
        end = table.index(0, off + NAME_BYTES)        # half-width kana reading: drawn as furigana over the name
        table[off + NAME_BYTES:end] = bytes(end - off - NAME_BYTES)
        pak.write(p, EQUIP_DESC + (n, 4), desc_bytes(table_desc(f'{n:03}', v)))
    pak.write(p, EQUIP, bytes(table))

    if not GOODS_EN.exists():
        return
    table = bytearray(pak.read(p, GOODS))
    goods = json.loads(GOODS_EN.read_text('utf-8'))
    for rec, name in goods['names'].items():
        rec = int(rec)
        assert table[rec * GOODS_REC], f'goods record {rec} has no name'
        table[rec * GOODS_REC:rec * GOODS_REC + NAME_BYTES] = name_field(name)
    for k, desc in goods['descs'].items():
        pak.write(p, GOODS_DESC + (int(k), 4), desc_bytes(desc))
    pak.write(p, GOODS, bytes(table))


def extract(p):
    table = pak.read(p, GOODS)
    names = {f'{rec:03}': table[rec * GOODS_REC:rec * GOODS_REC + NAME_BYTES].split(b'\0')[0].decode('cp932')
             for rec in goods_records(table)}
    descs = {f'{k:03}': pak.read(p, GOODS_DESC + (k, 4)).rstrip(b'\0').decode('cp932').replace('\r\n', '')
             for k in range(len(pak.entry(p, GOODS_DESC).data.entries))}
    GOODS_JA.write_text(json.dumps({'names': names, 'descs': descs}, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(names), 'names,', len(descs), 'descs ->', GOODS_JA)


def check() -> int:
    errs = 0
    jobs = []
    if ITEMS_EN.exists():
        for k, v in json.loads(ITEMS_EN.read_text('utf-8')).items():
            jobs.append((f'items {k}', name_field, table_name(v)))
            jobs.append((f'items {k} text', desc_bytes, table_desc(k, v)))
    if GOODS_EN.exists():
        goods = json.loads(GOODS_EN.read_text('utf-8'))
        jobs += [(f'goods name {k}', name_field, v) for k, v in goods['names'].items()]
        jobs += [(f'goods desc {k}', desc_bytes, v) for k, v in goods['descs'].items()]
    for where, f, arg in jobs:
        try:
            f(arg)
        except (AssertionError, ValueError) as e:
            errs += 1
            print(f'{where}: {e}')
    print('ok' if not errs else f'{errs} errors')
    return errs


if __name__ == '__main__':
    if sys.argv[1] == 'extract':
        import build
        extract(build.load()[1])
    else:
        sys.exit(1 if check() else 0)
