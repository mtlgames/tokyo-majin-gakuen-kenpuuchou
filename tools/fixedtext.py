"""Fixed-width row tables: each row is a Shift-JIS field padded with full-width spaces (plus, in the synopsis,
an 8-byte cue tag) and '\\n'; a fixed number of rows make one record.

  oldschool (0, 17, 96): 45 Old School Building challenge cards, 10 rows of 16 cells (title, 【登場】, 【場所】,
                         【制限】, goal rows; centred with leading full-width spaces)
  briefs    (0, 17, 97): 50 challenge briefs, 4 rows of 20 cells
  synopsis  (0, 26, 25): 22 chapter synopses, 16 rows of 13 cells + tag (`ara_NNNN` on some rows, `ara_dumy` on the
                         last tagged one; meaning not read yet), drawn vertically over art; %s = player name parts

script/ja/<name>.json: {record: {"text": rows joined by \\n, trailing padding stripped, "tags": {row: tag}}}.

    .venv/Scripts/python -X utf8 tools/fixedtext.py extract   -> script/ja/{oldschool,briefs,synopsis}.json
"""
import json
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
FW = '　'
# name: (path, text cells per row, tag bytes, rows per record)
TABLES = {'oldschool': ((0, 17, 96), 16, 0, 10), 'briefs': ((0, 17, 97), 20, 0, 4),
          'synopsis': ((0, 26, 25), 13, 8, 16)}
BLANK_TAG = b' ' * 8


def parse(d: bytes, cells: int, tag: int, per: int) -> dict:
    w = cells * 2 + tag + 1
    assert len(d) % (w * per) == 0, (len(d), w, per)
    out = {}
    for k in range(len(d) // (w * per)):
        rows, tags = [], {}
        for i in range(per):
            r = d[(k * per + i) * w:(k * per + i + 1) * w]
            assert r.endswith(b'\n')
            rows.append(r[:cells * 2].decode('cp932').rstrip(FW))
            if tag and r[cells * 2:-1] != BLANK_TAG:
                tags[str(i)] = r[cells * 2:-1].decode('ascii')
        out[f'{k:03}'] = {'text': '\n'.join(rows), **({'tags': tags} if tag else {})}
    return out


def row_bytes(text: str, cells: int) -> bytes:
    b = text.encode('cp932')
    assert len(b) <= cells * 2 and len(b) % 2 == 0, f'{len(b)} bytes, field {cells * 2}: {text!r}'
    return b + FW.encode('cp932') * (cells - len(b) // 2)


def unparse(recs: dict, cells: int, tag: int, per: int) -> bytes:
    out = b''
    for k in sorted(recs):
        rows = recs[k]['text'].split('\n')
        assert len(rows) == per, (k, len(rows))
        tags = recs[k].get('tags', {})
        for i, r in enumerate(rows):
            out += row_bytes(r, cells) + (tags[str(i)].encode('ascii') if str(i) in tags else BLANK_TAG)[:tag] + b'\n'
    return out


NAME = 12  # letters a player-name %s can take (name fields hold 12)


def wrap(text: str, width: int, per: int) -> list:
    """Greedy word wrap of one paragraph into `per` rows of `width` letters (a %s counts as NAME letters)."""
    rows = ['']
    for w in text.split():
        cand = (rows[-1] + ' ' + w).strip()
        if len(cand.replace('%s', '#' * NAME)) > width:
            rows.append(w)
        else:
            rows[-1] = cand
    assert len(rows) <= per, f'{len(rows)} rows > {per}: {text[:40]!r}'
    return rows + [''] * (per - len(rows))


def english(recs: dict, cells: int, tag: int, per: int, ja: dict) -> bytes:
    """English records over the Japanese ones (tags kept from ja; leading full-width spaces in a row centre it)."""
    out = b''
    for k in sorted(ja):
        rows = wrap(recs[k]['text'], cells * 2, per) if k in recs and '\n' not in recs[k]['text'] \
            else recs.get(k, ja[k])['text'].split('\n')
        assert len(rows) == per, (k, len(rows))
        tags = ja[k].get('tags', {})
        for i, r in enumerate(rows):
            body = r.lstrip(FW)
            lead = FW * (len(r) - len(body))
            # %s (synopsis player name) stays raw ASCII: pairing it would hide it from the game's printf
            b = r.encode('cp932') if k not in recs else lead.encode('cp932') + b'%s'.join(
                glyphs.encode(glyphs.normalize(s)) for s in body.split('%s'))
            assert len(b) <= cells * 2, f'{k} row {i}: {len(b) // 2} cells > {cells}: {r!r}'
            b += FW.encode('cp932') * (cells - len(b) // 2)
            out += b + (tags[str(i)].encode('ascii') if str(i) in tags else BLANK_TAG)[:tag] + b'\n'
    return out


def patch(p, en: dict = None):
    """en: {table name: {record: {"text"}}}; default script/en/<name>.json where present."""
    for name, (path, *shape) in TABLES.items():
        recs = (en or {}).get(name)
        f = ROOT / 'script' / 'en' / f'{name}.json'
        if recs is None and en is None and f.exists():
            recs = json.loads(f.read_text('utf-8'))
        if recs:
            pak.write(p, path, english(recs, *shape, parse(pak.read(p, path), *shape)))


def extract(p):
    for name, (path, *shape) in TABLES.items():
        recs = parse(pak.read(p, path), *shape)
        f = ROOT / 'script' / 'ja' / f'{name}.json'
        f.write_text(json.dumps(recs, ensure_ascii=False, indent=1) + '\n', 'utf-8')
        print(len(recs), name, '->', f)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
