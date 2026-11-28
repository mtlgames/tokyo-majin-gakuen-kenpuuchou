"""Choice words in the scenario flow bytecode (odd leaves of (1, 10)): 1245 records `00 02 00 i` + a 36-byte
NUL-padded Shift-JIS slot (34 bytes of text at most, the Japanese max). Fixed slots, no pointers: edited in place.
Found 2026-11-29 (s147 生物室へ移動する / まだ、教室に残る); quizzes s205-s209 hold most of them.

script/ja/choices.json: {"sNNN" (flow leaf): {"offset": Japanese}}; script/en/choices.json the same shape.

    .venv/Scripts/python -X utf8 tools/choicetext.py extract   -> script/ja/choices.json
"""
import json
import re
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'choices.json', ROOT / 'script' / 'en' / 'choices.json'
SCRIPTS = (1, 10)
SLOT = 36
HEAD = re.compile(rb'\x00\x02\x00[\x00-\xff](?=[\x81-\x9f\xe0-\xef][\x40-\x7e\x80-\xfc])')


def parse(d: bytes) -> dict:
    """{offset: text} for each record whose slot starts with a Japanese character."""
    out = {}
    for m in HEAD.finditer(d):
        s = m.end()
        slot = d[s:s + SLOT]
        text, _, pad = slot.partition(b'\0')
        if len(slot) < SLOT or any(pad):
            continue
        try:
            out[s] = text.decode('cp932')
        except UnicodeDecodeError:
            continue
    return out


def replace(d: bytes, en: dict) -> bytes:
    """en: {offset (str or int): English}; each slot must already hold a choice."""
    b, ja = bytearray(d), parse(d)
    for o, t in en.items():
        o = int(o)
        assert o in ja, f'no choice slot at {o}'
        e = glyphs.encode(glyphs.normalize(t))
        assert len(e) < SLOT - 1, f'{len(e) // 2} cells > {(SLOT - 2) // 2}: {t!r}'
        b[o:o + SLOT] = e.ljust(SLOT, b'\0')
    return bytes(b)


def flows(p):
    return range(1, len(pak.entry(p, SCRIPTS).data.entries), 2)


def patch(p, en: dict = None):
    if en is None:
        if not EN.exists():
            return
        en = json.loads(EN.read_text('utf-8'))
    for sid, recs in en.items():
        path = SCRIPTS + (int(sid[1:]),)
        pak.write(p, path, replace(pak.read(p, path), recs))


def extract(p):
    out = {}
    for k in flows(p):
        recs = parse(pak.read(p, SCRIPTS + (k,)))
        if recs:
            out[f's{k:03}'] = {str(o): t for o, t in recs.items()}
    JA.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(sum(map(len, out.values())), 'choices in', len(out), 'flows ->', JA)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
