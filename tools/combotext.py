"""Combo (方陣技) cut-in text in battle: (2, 13, 0), 1551 records of 82 bytes, one table for all 37 combos.

Record: u16 id, u16 op, u16 args at +4.., a 64-byte NUL-padded Shift-JIS field at +18. Ops with text:
1 = combo label (方陣技NN, data), 20 = voice file (VO_xxx_yy, data), 9 = a caption row (arg +4: 0 = speaker
【name】, 4 = spoken line). Rows are centred with full-width spaces; about half start with ｜ (meaning unknown yet,
kept as is; it pads where the centring needs half a cell, so maybe a half-width blank). Only op 9 is text.
script/en/combo.json {record: English row}, centred on insert.

    .venv/Scripts/python -X utf8 tools/combotext.py extract   -> script/ja/combo.json {record: row}
"""
import json
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'combo.json', ROOT / 'script' / 'en' / 'combo.json'
TABLE, REC, TEXT_AT = (2, 13, 0), 82, 18
FIELD = REC - TEXT_AT
CAPTION = 9
ROW_CELLS = 21      # 436 of 441 Japanese rows are 21 cells, centred (unmeasured: phase 5)
FW = '　'


def op(rec: bytes) -> int:
    return int.from_bytes(rec[2:4], 'little')


def records(d: bytes) -> list:
    assert len(d) % REC == 0, f'{len(d)} bytes is not a whole number of {REC}-byte records'
    return [d[i:i + REC] for i in range(0, len(d), REC)]


def decode(rec: bytes) -> str:
    return rec[TEXT_AT:].rstrip(b'\0').decode('cp932')


def field(text) -> bytes:
    b = text.encode('cp932') if isinstance(text, str) else text
    assert len(b) < FIELD, f'{len(b)} bytes > {FIELD - 1}: {text!r}'
    return b.ljust(FIELD, b'\0')


def english_field(text: str) -> bytes:
    """English row centred in ROW_CELLS cells like the Japanese (full-width spaces; letter pairs are one cell)."""
    if text.startswith('【') and text.endswith('】'):      # speaker row: the brackets stay full-width
        b = '【'.encode('cp932') + glyphs.encode(glyphs.normalize(text[1:-1])) + '】'.encode('cp932')
    else:
        b = glyphs.encode(glyphs.normalize(text))
    n = len(b) // 2
    assert n <= ROW_CELLS, f'{n} cells > {ROW_CELLS}: {text!r}'
    left = (ROW_CELLS - n) // 2
    return field((FW * left).encode('cp932') + b + (FW * (ROW_CELLS - n - left)).encode('cp932'))


def patch(p, en: dict = None):
    if en is None:
        if not EN.exists():
            return
        en = json.loads(EN.read_text('utf-8'))
    recs = records(pak.read(p, TABLE))
    for k, text in en.items():
        r = recs[int(k)]
        assert op(r) == CAPTION, f'combo record {k} is not a caption'
        recs[int(k)] = r[:TEXT_AT] + english_field(text)
    pak.write(p, TABLE, b''.join(recs))


def extract(p):
    rows = {f'{k:04}': decode(r) for k, r in enumerate(records(pak.read(p, TABLE))) if op(r) == CAPTION}
    JA.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(rows), 'caption rows ->', JA)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
