"""Marker build (phase 5 width gate): every non-blank row of the tables below becomes "[id] The quick brown
fox..." filled to the row's full cell width (Japanese centring dropped), so each box shows its id and how much
English fits. One-row arm9 strings (script/ja/arm9.json) get markers that fill their byte room.

    .venv/Scripts/python -X utf8 tools/debug/scenes.py --markers synopsis schedule ...   (debug ROM only)
"""
import json
from pathlib import Path

import chattext
import choicetext
import combotext
import fixedtext
import uitext
import validate

ROOT = Path(__file__).resolve().parent.parent
FOX = 'The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. '
FW = '　'
CHAT_ROW = chattext.ROW_CELLS   # 256 px; the old choice freeze was the centring loop (D37, chattext.patch_arm9)
CHOICE = chattext.CHOICE_CELLS


def marker(tag: str, cells: int) -> str:
    """cells*2 letters (a pair code = one cell), starting with the tag; no trailing space."""
    return (f'[{tag}]' + FOX * 4)[:cells * 2].rstrip()


def patch(p):
    ja = lambda n: json.loads((ROOT / 'script' / 'ja' / f'{n}.json').read_text('utf-8'))
    combotext.patch(p, {k: marker(k, combotext.ROW_CELLS) for k, v in ja('combo').items() if v.strip(FW + '｜')})
    speakers = validate.speakers()
    chats = {}
    for k, leaf in ja('chat').items():
        msgs = []
        for i, m in enumerate(leaf['msgs']):
            room = CHAT_ROW - (len(speakers.get(m['speaker'], m['speaker'])) + 1) // 2 - 2
            rows = [marker(f'{k}.{i}{j}', room) if j == 0 or r else '' for j, r in enumerate(m['text'].split('\n'))]
            msgs.append({'speaker': m['speaker'], 'text': '\n'.join(rows)})
        chats[k] = {'msgs': msgs, 'choices': [marker(f'{k}c{i}', CHOICE) for i in range(chattext.CHOICES)]}
    chattext.patch(p, chats, speakers)
    tables = {}
    for name, (_, cells, _, _) in fixedtext.TABLES.items():
        tables[name] = {k: {'text': '\n'.join(marker(f'{k}.{i}', cells) if r.strip(FW) else ''
                                              for i, r in enumerate(rec['text'].split('\n')))}
                        for k, rec in ja(name).items()}
    fixedtext.patch(p, tables)
    choicetext.patch(p, {sid: {o: marker(f'{sid[1:]}.{i}', (choicetext.SLOT - 2) // 2) for i, o in enumerate(recs)}
                         for sid, recs in ja('choices').items()})
    done = uitext.load()['arm9']
    for n, (at, t) in enumerate(ja('arm9').items()):   # one-row strings: as many letters as their room holds
        if '\n' in t or '%' in t or at.lower() in {k.lower() for k in done}:
            continue
        a = int(at, 16)
        room = (a + len(t.encode('cp932')) + 4) // 4 * 4 - a     # to the 4-byte boundary after the NUL
        en = marker(str(n), (room - 1) // 2)                      # tag = row number in arm9.json (few new pairs)
        uitext.encode(en)                                         # assign its pairs before the scratch codes
        uitext.ARM9_EXTRA[f'0x{a:x}'] = [t, en]
