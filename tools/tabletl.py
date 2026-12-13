"""Translator batches for the table leftovers tmtables.py could not fill (work/tl/tables_todo.json): chat, combo.

    python -X utf8 tools/tabletl.py split            # -> work/tl/chat_NN.tsv, work/tl/combo_NN.tsv
    python -X utf8 tools/tabletl.py check BATCH..    # checks work/tl/BATCH.out.tsv (fit, ASCII, every id once)
    python -X utf8 tools/tabletl.py merge BATCH..    # -> script/en/chat.json / combo.json (refuses on errors)

Input rows: id, speaker (English, `-` none), limit, Japanese (` / ` = row break), PS1 hint (`-` none).
chat ids: LEAF:mN = reply message N (4 per leaf: the opener, then one reply per choice), LEAF:cN = choice word N.
A chat message wraps to 4 rows after `【Speaker】` (D37); a choice is one row of chattext.CHOICE_CELLS cells.
combo ids: the caption row; `# ctx` lines show the cut-in's neighbouring rows. One row, centred, 21 cells.
"""
import collections
import json
import sys
from pathlib import Path

import chattext
import combotext
import glyphs
import tm
import tmtables
import validate

ROOT = Path(__file__).resolve().parents[1]
TL = ROOT / 'work/tl'
FW = '　'


def ps1_chat():
    ja = json.loads((tm.PSX / 'script/ja/TALK.json').read_text('utf-8'))
    en = json.loads((tm.PSX / 'script/en/TALK.json').read_text('utf-8'))
    return {(m['speaker'], tm.loose(m['text'])): en.get(m['id'], '-') for m in ja if m['kind'] == 'talk'}


def split():
    todo = json.loads((TL / 'tables_todo.json').read_text('utf-8'))
    sp = validate.speakers()
    hint = ps1_chat()
    chat = json.loads(chattext.JA.read_text('utf-8'))
    rows = []
    for k in todo['chat']:
        for i, m in enumerate(chat[k]['msgs']):
            name = sp.get(m['speaker'], m['speaker'])
            px = (chattext.ROW_CELLS - tmtables.cells(name) - 2) * glyphs.FW_PX
            rows.append(f"{k}:m{i}\t{name}\t{chattext.ROWS} rows x {px} px\t{m['text'].replace(chr(10), ' / ')}\t"
                        f"{hint.get((m['speaker'], tm.loose(m['text'])), '-')}")
        rows += [f'{k}:c{i}\t-\t{chattext.CHOICE_CELLS} cells\t{c}\t-' for i, c in enumerate(chat[k]['choices'])]
    write('chat', rows, lambda r: r.split(':')[0], 160)
    combo = json.loads(combotext.JA.read_text('utf-8'))
    have = json.loads(combotext.EN.read_text('utf-8'))
    mem = tmtables.memory(['COMBO'])
    keys = sorted(combo)
    rows = []
    for k in todo['combo']:
        i = keys.index(k)
        ctx = [f"# ctx {n}\t{combo[n].strip(FW)}\t{have.get(n, '-')}" for n in keys[max(0, i - 2):i + 3] if n != k]
        t = combo[k].replace(FW, ' ').strip()
        rows.append('\n'.join(ctx) + f"\n{k}\t-\t{combotext.ROW_CELLS} cells\t{t}\t{mem.get(tm.loose(t), '-')}")
    write('combo', rows, lambda r: r, 120)


def write(name, rows, group, per):
    batches, cur, last = [], [], None
    for r in rows:
        g = group(r.split('\t')[0].split('\n')[-1])
        if len(cur) >= per and g != last:
            batches.append(cur)
            cur = []
        cur.append(r)
        last = g
    batches.append(cur)
    for n, b in enumerate(batches, 1):
        (TL / f'{name}_{n:02}.tsv').write_text('\n'.join(b) + '\n', 'utf-8', newline='\n')
    print(name, len(rows), 'rows ->', len(batches), 'batches')


def load(batch):
    ids = [ln.split('\t')[0] for ln in (TL / f'{batch}.tsv').read_text('utf-8').splitlines() if not ln.startswith('#')]
    meta = {ln.split('\t')[0]: ln.split('\t') for ln in (TL / f'{batch}.tsv').read_text('utf-8').splitlines()
            if not ln.startswith('#')}
    out = collections.OrderedDict()
    for ln in (TL / f'{batch}.out.tsv').read_text('utf-8').splitlines():
        if ln.strip():
            i, _, e = ln.partition('\t')
            out[i] = e
    return ids, meta, out


def errors(batch):
    ids, meta, out = load(batch)
    errs = [f'{i}: missing' for i in ids if i not in out] + [f'{i}: not in batch' for i in out if i not in meta]
    for i, e in out.items():
        if i not in meta:
            continue
        if not e.strip() or not e.isascii() or '\t' in e:
            errs.append(f'{i}: empty or non-ASCII')
        elif batch.startswith('combo'):
            if tmtables.cells(e) > combotext.ROW_CELLS:
                errs.append(f'{i}: {tmtables.cells(e)} cells > {combotext.ROW_CELLS}')
        elif ':c' in i:
            if tmtables.cells(e) > chattext.CHOICE_CELLS:
                errs.append(f'{i}: {tmtables.cells(e)} cells > {chattext.CHOICE_CELLS}')
        elif not tmtables.chat_rows(e, meta[i][1]):
            errs.append(f'{i}: over {chattext.ROWS} rows')
    return errs, out


def main(cmd, batches):
    if cmd == 'split':
        return split()
    bad = 0
    merged = {'chat': {}, 'combo': {}}
    for b in batches:
        errs, out = errors(b)
        for e in errs:
            print(b, e)
        bad += len(errs)
        if cmd == 'check' and not errs:
            print(b, 'OK', len(out))
        if b.startswith('combo'):
            ja = json.loads(combotext.JA.read_text('utf-8'))
            # rows with no kana/kanji (＃【＄】 = a name-tag placeholder, full-width Latin) stay as the game has them
            merged['combo'].update({i: e for i, e in out.items() if any('぀' <= c <= '鿿' for c in ja[i])})
        else:
            for i, e in out.items():
                k, _, f = i.partition(':')
                leaf = merged['chat'].setdefault(k, {'msgs': [None] * 4, 'choices': [None] * 3})
                if f[0] == 'c':
                    leaf['choices'][int(f[1:])] = e
                else:
                    leaf['msgs'][int(f[1:])] = e
    if cmd != 'merge':
        return bad
    if bad:
        sys.exit(f'{bad} errors: not merged')
    chat = json.loads(chattext.JA.read_text('utf-8'))
    sp = validate.speakers()
    for name, add in merged.items():
        f = ROOT / 'script/en' / f'{name}.json'
        cur = json.loads(f.read_text('utf-8'))
        for k, v in add.items():
            if name == 'chat':
                msgs = chat[k]['msgs']
                v = {'msgs': [{'speaker': m['speaker'], 'text': tmtables.chat_rows(e, sp.get(m['speaker'], m['speaker']))}
                              for m, e in zip(msgs, v['msgs'], strict=True)], 'choices': v['choices']}
            cur[k] = v
        f.write_text(json.dumps(dict(sorted(cur.items())), ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
        print(name, len(add), 'merged ->', f)


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('split', 'check', 'merge'):
        sys.exit(__doc__)
    sys.exit(1 if main(sys.argv[1], sys.argv[2:]) else 0)
