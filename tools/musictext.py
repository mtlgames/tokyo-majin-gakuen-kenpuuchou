"""Oboro Kitan music player (Music Room -> Listen), PAK (0, 18): fixed-width Shift-JIS tables in the module's own
12 px text font (0/18/45, which gets the letter pairs like every text font).

  bgm   (0, 18, 50):       43 track titles, 9 cells + 7-byte tag `BGM_Mnn` each, then a NUL
  names (0, 18, 196):      145 voice owners, 11 cells each, then 2 NULs
  voice (0, 18, 51..195):  one file per owner: `VO_nnn_nn` NUL '\\n' + 3 rows of 11 cells + '\\n' per line

script/ja/music.json: {"bgm": {"M01": title}, "names": {"001": name}, "voice": {"001_01": rows joined by \\n}};
padding stripped. script/en/music.json has the same keys; a missing key keeps the Japanese.

    .venv/Scripts/python -X utf8 tools/musictext.py extract   -> script/ja/music.json
"""
import json
import re
import sys
import textwrap
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
FW = '　'
BGM, NAMES, VOICE = (0, 18, 50), (0, 18, 196), range(51, 196)
VO = re.compile(rb'VO_(\d{3}_\d{2})(.)\n((?:[^\n]{22}\n){3})', re.S)    # (.) is NUL, 'A' after 009_48


def field(text: str, cells: int, en: bool) -> bytes:
    b = glyphs.encode(glyphs.normalize(text)) if en and text else text.encode('cp932')
    assert len(b) <= cells * 2 and len(b) % 2 == 0, f'{len(b) // 2} cells > {cells}: {text!r}'
    return b + FW.encode('cp932') * (cells - len(b) // 2)


def parse(p) -> dict:
    d = pak.read(p, BGM)
    assert len(d) % 25 == 1 and d[-1] == 0
    bgm = {d[k + 22:k + 25].decode('ascii'): d[k:k + 18].decode('cp932').rstrip(FW) for k in range(0, len(d) - 1, 25)}
    d = pak.read(p, NAMES)
    names = {f'{k // 22 + 1:03}': d[k:k + 22].decode('cp932').rstrip(FW) for k in range(0, len(d) - 2, 22)}
    voice = {}
    for n in VOICE:
        d = pak.read(p, (0, 18, n))
        ms = list(VO.finditer(d))
        assert ms and sum(len(m.group(0)) for m in ms) == len(d), n
        for m in ms:
            rows = m.group(3).split(b'\n')[:3]
            voice[m.group(1).decode()] = '\n'.join(r.decode('cp932').rstrip(FW) for r in rows).rstrip('\n')
    return {'bgm': bgm, 'names': names, 'voice': voice}


def patch(p, en: dict = None):
    f = ROOT / 'script' / 'en' / 'music.json'
    if en is None:
        if not f.exists():
            return
        en = json.loads(f.read_text('utf-8'))
    ja = parse(p)
    pick = {s: {k: (en.get(s, {})[k], True) if k in en.get(s, {}) else (v, False) for k, v in ja[s].items()}
            for s in ja}
    d = pak.read(p, BGM)
    pak.write(p, BGM, b''.join(field(t, 9, e) + d[k * 25 + 18:k * 25 + 25]
                               for k, (t, e) in enumerate(pick['bgm'].values())) + b'\0')
    d = pak.read(p, NAMES)
    pak.write(p, NAMES, b''.join(field(t, 11, e) for t, e in pick['names'].values()) + d[-2:])
    for n in VOICE:
        out = b''
        for m in VO.finditer(pak.read(p, (0, 18, n))):
            k = m.group(1).decode()
            t, e = pick['voice'][k]
            # English without '\n' wraps by words: 11 cells = 22 letters a row (pairs)
            rows = t.split('\n') if '\n' in t or not e else textwrap.wrap(t, 22)
            assert len(rows) <= 3, f'voice {k}: more than 3 rows: {t!r}'
            rows = (rows + ['', '', ''])[:3]
            out += b'VO_' + k.encode() + m.group(2) + b'\n' +b''.join(field(r, 11, e) + b'\n' for r in rows)
        pak.write(p, (0, 18, n), out)


def extract(p):
    f = ROOT / 'script' / 'ja' / 'music.json'
    recs = parse(p)
    f.write_text(json.dumps(recs, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print({k: len(v) for k, v in recs.items()}, '->', f)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
