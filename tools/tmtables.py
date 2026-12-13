"""Fill the NDS tables from the PS1 translations (per-game override, D17): chat, combo captions, choice words,
Old School cards/briefs.

    python -X utf8 tools/tmtables.py [--dry]    # writes script/en/{chat,combo,choices,oldschool,briefs}.json (never overwrites),
                                                # and work/tl/tables_todo.json: entries with no PS1 match or no fit
Sources: ../tokyo-majin-gakuen-kenpuuchou-psx/script/{ja,en}/{TALK,COMBO,CHOICE}.json and the Oboro Kitan repo's
COMBO/CHOICE. Matching is on tm.loose() Japanese (chat: speaker too); English must fit the NDS field.
"""
import collections
import json
import sys
from pathlib import Path

import chattext
import combotext
import glyphs
import tm
import validate

ROOT = Path(__file__).resolve().parents[1]
FW = '　'


def load(repo, name):
    ja = json.loads((repo / 'script/ja' / f'{name}.json').read_text('utf-8'))
    en = json.loads((repo / 'script/en' / f'{name}.json').read_text('utf-8'))
    return ja, en


def memory(names):
    out = {}
    for repo in (tm.PSX, tm.OBORO):
        for name in names:
            if (repo / 'script/ja' / f'{name}.json').exists():
                ja, en = load(repo, name)
                for m in ja:
                    if m['id'] in en:
                        out.setdefault(tm.loose(m['text']), en[m['id']])
    return out


def cells(text):
    if text.startswith('【') and text.endswith('】'):
        return cells(text[1:-1]) + 2
    return len(glyphs.encode(glyphs.normalize(text))) // 2


def chat_rows(text, name):
    """English message -> chattext.ROWS rows (row 1 after 【name】, the others indented to the same column), or None."""
    tag = len(glyphs.encode(glyphs.normalize(name))) // 2 + 2
    try:
        rows = glyphs.wrap(text, (chattext.ROW_CELLS - tag) * glyphs.FW_PX)
    except ValueError:
        return None
    return '\n'.join(rows + [''] * (chattext.JA_ROWS - len(rows))) if len(rows) <= chattext.ROWS else None


def fill_chat(sp, todo):
    ja, en = load(tm.PSX, 'TALK')
    groups = collections.defaultdict(list)          # PS1 talk group -> its entries in order
    by_key = {}
    for m in ja:
        groups[m['id'].rsplit('-', 1)[0]].append(m)
        if m['kind'] == 'talk':
            by_key.setdefault((m['speaker'], tm.loose(m['text'])), m['id'])
    out = {}
    for k, leaf in json.loads(chattext.JA.read_text('utf-8')).items():
        msgs, ok = [], True
        for m in leaf['msgs']:
            pid = by_key.get((m['speaker'], tm.loose(m['text'])))
            rows = pid in en and chat_rows(en[pid], sp.get(m['speaker'], m['speaker']))
            if not rows:
                ok = False
                break
            msgs.append({'speaker': m['speaker'], 'text': rows})
        pid = by_key.get((leaf['msgs'][0]['speaker'], tm.loose(leaf['msgs'][0]['text'])))
        ch = [en.get(c['id']) for c in groups.get(pid.rsplit('-', 1)[0], []) if c['kind'] == 'choice'] if pid else []
        if ok and len(ch) == len(leaf['choices']) and all(c and cells(c) <= chattext.CHOICE_CELLS for c in ch):
            out[k] = {'msgs': msgs, 'choices': ch}
        else:
            todo['chat'].append(k)
    return out


def fill_combo(sp, todo):
    mem = memory(['COMBO'])
    out = {}
    for k, row in json.loads(combotext.JA.read_text('utf-8')).items():
        t = row.replace(FW, '').replace('｜', '')
        if not t:
            continue
        if t.startswith('【') and t.endswith('】'):
            e = sp.get(t[1:-1])
            e = e and f'【{e}】'
        else:
            e = mem.get(tm.loose(t))
        if e and cells(e) <= combotext.ROW_CELLS:
            out[k] = e
        else:
            todo['combo'].append(k)
    return out


def fill_choices(todo):
    mem = memory(['CHOICE'])
    out = {}
    import choicetext
    for sid, recs in json.loads(choicetext.JA.read_text('utf-8')).items():
        for o, t in recs.items():
            e = mem.get(tm.loose(t))
            if e and len(glyphs.encode(glyphs.normalize(e))) < choicetext.SLOT - 1:
                out.setdefault(sid, {})[o] = e
            else:
                todo['choices'].append(f'{sid}:{o}')
    return out


def fill_fixed(name, todo):
    """Old School cards/briefs (fixedtext) row by row from the Oboro repo's TRIAL.json (line-aligned ja/en)."""
    import fixedtext
    cells_per_row = fixedtext.TABLES[name][1]
    ja_t = json.loads((tm.OBORO / 'script/ja/TRIAL.json').read_text('utf-8'))
    en_t = json.loads((tm.OBORO / 'script/en/TRIAL.json').read_text('utf-8'))
    mem = {}
    for m in ja_t:
        for a, b in zip(m['text'].split('\n'), en_t[m['id']].split('\n'), strict=True):
            if a.strip(FW):
                mem.setdefault(tm.loose(a.strip(FW)), b.strip())
    out = {}
    for k, rec in json.loads((ROOT / 'script/ja' / f'{name}.json').read_text('utf-8')).items():
        rows, ok = [], True
        for row in rec['text'].split('\n'):
            body = row.lstrip(FW)
            e = mem.get(tm.loose(body)) if body else ''
            if e is None or cells(e) > cells_per_row:
                ok = False
                break
            rows.append(FW * ((cells_per_row - cells(e)) // 2) + e if row != body else e)  # centred rows stay centred
        if ok:
            out[k] = {'text': '\n'.join(rows)}
        else:
            todo[name].append(k)
    return out


def main(dry):
    sp = validate.speakers()
    todo = collections.defaultdict(list)
    new = {'chat': fill_chat(sp, todo), 'combo': fill_combo(sp, todo), 'choices': fill_choices(todo),
           'oldschool': fill_fixed('oldschool', todo), 'briefs': fill_fixed('briefs', todo)}
    for name, add in new.items():
        f = ROOT / 'script/en' / f'{name}.json'
        old = json.loads(f.read_text('utf-8')) if f.exists() else {}
        if name == 'choices':
            merged = {s: {**add.get(s, {}), **old.get(s, {})} for s in sorted({*add, *old})}
        else:
            merged = dict(sorted({**add, **old}.items()))
        n = sum(map(len, add.values())) if name == 'choices' else len(add)
        print(f'{name}: {n} from PS1, {len(todo[name])} left')
        if not dry:
            f.write_text(json.dumps(merged, ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
    if not dry:
        (ROOT / 'work/tl').mkdir(parents=True, exist_ok=True)
        (ROOT / 'work/tl/tables_todo.json').write_text(json.dumps(todo, indent=0), 'utf-8')


if __name__ == '__main__':
    main('--dry' in sys.argv)
