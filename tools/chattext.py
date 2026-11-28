"""Chat lines (free-time talks with party members): (0, 3, 14, n), 302 leaves of Shift-JIS, CRLF rows.

Each leaf: 4 messages of 3 rows (the opener, then the reply to each of the 3 choices), then the 3 choice words.
A message's first row starts 【speaker】, its other rows are indented with full-width spaces to the text column
(13 empty rows have no indent: "bare" row numbers). script/ja/chat.json: {leaf: {"msgs": [{"speaker", "text" (rows joined by \\n)}],
"choices": [3]}}.

    .venv/Scripts/python -X utf8 tools/chattext.py extract   -> script/ja/chat.json
"""
import json
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'chat.json', ROOT / 'script' / 'en' / 'chat.json'
DIR = (0, 3, 14)
MSGS, ROWS, CHOICES = 4, 3, 3
# Japanese maxima (42 / 14 bytes); markers at 22 / 10 cells froze the game when the chat opened, 21 / 7 work
ROW_CELLS, CHOICE_CELLS = 21, 7
FW = '　'


def parse(b: bytes) -> dict:
    rows = b.decode('cp932').split('\r\n')
    assert rows[-1] == '' and len(rows) == MSGS * ROWS + CHOICES + 1, len(rows)
    msgs = []
    for m in range(MSGS):
        first, *rest = rows[m * ROWS:(m + 1) * ROWS]
        assert first.startswith('【') and '】' in first, first
        speaker, text = first[1:].split('】', 1)
        ind = len(speaker) + 2
        assert all(r == '' or r[:ind] == FW * ind for r in rest), rest
        msg = {'speaker': speaker, 'text': '\n'.join([text] + [r[ind:] for r in rest])}
        if '' in rest:   # empty rows without the indent (13 in all; others are indent-only)
            msg['bare'] = [i + 1 for i, r in enumerate(rest) if r == '']
        msgs.append(msg)
    return {'msgs': msgs, 'choices': rows[MSGS * ROWS:-1]}


def unparse(leaf: dict) -> bytes:
    rows = []
    for m in leaf['msgs']:
        ind = FW * (len(m['speaker']) + 2)
        first, *rest = m['text'].split('\n')
        bare = m.get('bare', ())
        rows += [f"【{m['speaker']}】{first}"] + ['' if i + 1 in bare else ind + r for i, r in enumerate(rest)]
    return ''.join(r + '\r\n' for r in rows + leaf['choices']).encode('cp932')


def english(leaf: dict, speakers: dict) -> bytes:
    """English leaf: speakers from the glossary, rows as given (3 per message, no wrapping yet: phase 5 measures)."""
    rows = []
    for m in leaf['msgs']:
        name = glyphs.encode(glyphs.normalize(speakers.get(m['speaker'], m['speaker'])))
        ind = FW.encode('cp932') * (len(name) // 2 + 2)
        first, *rest = m['text'].split('\n')
        assert len(rest) == ROWS - 1, f"{len(rest) + 1} rows: {m['text']!r}"
        rows += [b'\x81y' + name + b'\x81z' + glyphs.encode(glyphs.normalize(first))]   # 【name】
        rows += [ind + glyphs.encode(glyphs.normalize(r)) if r else b'' for r in rest]
    rows += [glyphs.encode(glyphs.normalize(c)) for c in leaf['choices']]
    assert len(rows) == MSGS * ROWS + CHOICES
    for i, r in enumerate(rows):
        room = 2 * (ROW_CELLS if i < MSGS * ROWS else CHOICE_CELLS)
        assert len(r) <= room, f'row {i} is {len(r)} bytes (max {room}, longer freezes the game): {r!r}'
    return b''.join(r + b'\r\n' for r in rows)


def patch(p, en: dict = None, speakers: dict = None):
    if en is None:
        if not EN.exists():
            return
        en = json.loads(EN.read_text('utf-8'))
    if speakers is None:
        import validate
        speakers = validate.speakers()
    for k, leaf in en.items():
        pak.write(p, DIR + (int(k),), english(leaf, speakers))


def extract(p):
    n = len(pak.entry(p, DIR).data.entries)
    out = {f'{k:03}': parse(pak.read(p, DIR + (k,))) for k in range(n)}
    JA.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(out), 'chats ->', JA)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
