"""Text export for the skill's width gate: one "id<TAB>group<TAB>jp<TAB>en" row per string (newlines as \\n),
groups as in docs/boxes.tsv. English is empty where a table isn't translated yet.

    .venv/Scripts/python -X utf8 tools/textexport.py [OUT]            -> work/text.tsv
    python -X utf8 $SKILL/scripts/boxes.py work/text.tsv docs/boxes.tsv
"""
import json
import sys
from pathlib import Path

import fixedtext

ROOT = Path(__file__).resolve().parent.parent
FW = '　'
# arm9 strings whose screen is known (tools/debug/strwatch.lua); the rest stay in the unmeasured 'arm9' group
ARM9_GROUPS = {'0x02177e7c': 'oldschool_label', '0x02177e88': 'oldschool_label'}


def load(lang, name, default=None):
    f = ROOT / 'script' / lang / f'{name}.json'
    return json.loads(f.read_text('utf-8')) if f.exists() else ({} if default is None else default)


def rows():
    for f in sorted((ROOT / 'script' / 'ja').glob('s[0-9][0-9][0-9].json')):
        en = load('en', f.stem)
        for m in json.loads(f.read_text('utf-8')):
            yield m['id'], 'dialogue', m['text'], en.get(m['id'], '')
    en = load('en', 'chat')
    for k, leaf in load('ja', 'chat').items():
        for i, m in enumerate(leaf['msgs']):
            first, *rest = m['text'].split('\n')
            ind = FW * (len(m['speaker']) + 2)
            jp = '\n'.join([f"【{m['speaker']}】{first}"] + [ind + r if r else '' for r in rest])
            e = en.get(k, {}).get('msgs', [{}] * 4)[i].get('text', '')   # shortcut: English rows without 【name】
            yield f'chat{k}.{i}', 'chat', jp, e
        for i, c in enumerate(leaf['choices']):
            yield f'chat{k}c{i}', 'chat_choice', c, en.get(k, {}).get('choices', [''] * 3)[i]
    en = load('en', 'choices')
    for sid, recs in load('ja', 'choices').items():
        for o, t in recs.items():
            yield f'{sid}@{o}', 'choice', t, en.get(sid, {}).get(o, '')
    for name, group in (('synopsis', 'synopsis'), ('oldschool', 'oldschool'), ('briefs', 'briefs')):
        en = load('en', name)
        path, cells, _, per = fixedtext.TABLES[name]
        for k, rec in load('ja', name).items():
            e = en.get(k, {}).get('text', '')
            if e and '\n' not in e:   # a paragraph: the build wraps it the same way
                e = '\n'.join(fixedtext.wrap(e, cells * 2, per)).rstrip('\n')
            yield f'{name}{k}', group, rec['text'], e
    en = load('en', 'combo')
    for k, t in load('ja', 'combo').items():
        if t.strip(FW + '｜'):
            yield f'combo{k}', 'combo', t.strip(FW), en.get(k, '')
    done = {k.lower(): v for k, v in load('en', 'ui').get('arm9', {}).items()}
    for at, t in load('ja', 'arm9').items():   # Kitan place dialogue rows: 【name】 or an indent; the rest UI strings
        group = ('kitan_greeting' if t.startswith(('【', FW * 4)) else ARM9_GROUPS.get(at.lower(), 'arm9'))
        e = done.get(at.lower(), '')
        yield f'arm9_{at}', group, t, e[1] if isinstance(e, list) else e


def main(out=ROOT / 'work' / 'text.tsv'):
    esc = lambda s: s.replace('\t', ' ').replace('\r', '').replace('\n', '\\n')
    out = Path(out)
    out.parent.mkdir(exist_ok=True)
    n = 0
    with out.open('w', encoding='utf-8', newline='\n') as f:
        for r in rows():
            f.write('\t'.join(map(esc, r)) + '\n')
            n += 1
    print(n, 'strings ->', out)


if __name__ == '__main__':
    main(*sys.argv[1:])
