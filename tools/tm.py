"""Fill script/en from the PS1 translations (per-game override: reuse the PS1 English for consistency).

    python -X utf8 tools/tm.py stats        # how many NDS lines without English the PS1 memories cover
    python -X utf8 tools/tm.py fill         # add PS1 English to script/en/sNNN.json for ids without English (never overwrites)
    python -X utf8 tools/tm.py todo         # write work/tl/todo.json: {sid: [ids still without English]}

Sources: ../tokyo-majin-gakuen-kenpuuchou-psx/script/tm_ps1.json (main story, the PS1 repo's export) and
../tokyo-majin-gakuen-oboro-kitan-en/script/{ja,en}/S*.json (Oboro Kitan, docs/re/oboro-psx.md).
Key as in the PS1 repo's tm.py: speaker + text with ruby, breaks and spaces dropped, ・・・ as …; a second
pass drops the speaker and name tokens (only when that text has a single English across the memories).
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PSX = Path(os.environ.get('PSX_REPO', ROOT.parent / 'tokyo-majin-gakuen-kenpuuchou-psx'))
OBORO = Path(os.environ.get('OBORO_REPO', ROOT.parent / 'tokyo-majin-gakuen-oboro-kitan-en'))
TOKEN = re.compile(r'\{[a-z]+[0-9]*\}')


def norm(text):
    t = re.sub(r'[《«][^》»]*[》»]', '', text).replace('¦', '').replace('・・・', '…').replace('｜', '―').replace('♀', '')
    return re.sub(r'[\s　]', '', t)


def key(speaker, text):
    return f'{speaker or ""}|' + norm(text)


def loose(text):
    return TOKEN.sub('', norm(text)).replace('・', '').replace('…', '').replace('―', '').replace('ー', '')


def memories():
    """(strict {key: en}, loose {text: en or None if ambiguous})."""
    strict = {}
    for k, v in json.loads((PSX / 'script/tm_ps1.json').read_text('utf-8')).items():
        if not k.startswith('tech|'):
            strict.setdefault(k, v['en'])
    for f in sorted((OBORO / 'script/ja').glob('S[0-9]*.json')):
        en = json.loads((OBORO / 'script/en' / f.name).read_text('utf-8'))
        for m in json.loads(f.read_text('utf-8')):
            if m['id'] in en:
                strict.setdefault(key(m['speaker'], m['text']), en[m['id']])
    lo = {}
    for k, en in strict.items():
        t = loose(k.split('|', 1)[1])
        if len(t) < 6:                                  # short lines ("え？") differ by context
            continue
        lo[t] = en if lo.get(t, en) == en else None
    return strict, lo


def lines():
    for f in sorted((ROOT / 'script/ja').glob('s[0-9][0-9][0-9].json')):
        enf = ROOT / 'script/en' / f.name
        en = json.loads(enf.read_text('utf-8')) if enf.exists() else {}
        yield f.stem, json.loads(f.read_text('utf-8')), en


def tokens_ok(ja, en):
    return sorted(TOKEN.findall(ja)) == sorted(TOKEN.findall(en))


def hit(m, strict, lo):
    if not m['text'].strip():
        return None
    en = strict.get(key(m['speaker'], m['text']))
    if en is None:
        en = lo.get(loose(m['text']))
    return en if en and tokens_ok(m['text'], en) else None


def main(cmd):
    strict, lo = memories()
    tot = filled = 0
    todo = {}
    for sid, ja, en in lines():
        new = {}
        for m in ja:
            if m['id'] in en or not m['text'].strip():
                continue
            tot += 1
            h = hit(m, strict, lo)
            if h:
                new[m['id']] = h
            else:
                todo.setdefault(sid, []).append(m['id'])
        filled += len(new)
        if cmd == 'fill' and new:
            out = dict(sorted({**new, **en}.items()))      # existing English wins
            (ROOT / 'script/en' / f'{sid}.json').write_text(
                json.dumps(out, ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
    print(f'{tot} lines without English, {filled} from PS1 memories, {tot - filled} left')
    if cmd == 'todo':
        p = ROOT / 'work/tl/todo.json'
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(todo, indent=0), 'utf-8')
        print(p, sum(map(len, todo.values())), 'ids in', len(todo), 'scripts')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'stats')
