"""Music-player voice lines still without English: work/tl/music_todo.tsv (id, owner, JP, hint).

    .venv/Scripts/python -X utf8 tools/musictodo.py

hint = an existing English for the same JP (scripts, combo, chat) or the skill names the line contains
(script/en/skills.json), so shouts match the battle menus. Fill column 5 and merge with --merge.
    .venv/Scripts/python -X utf8 tools/musictodo.py --merge work/tl/music_todo.tsv
"""
import json
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
J = lambda p: json.loads((ROOT / p).read_text('utf-8'))
NORM = re.compile(r'[\s　！!？?…、。・～ー―｜]')


def norm(s):
    return NORM.sub('', s)


def known():
    m = {}
    for f in sorted((ROOT / 'script/en').glob('s[0-9][0-9][0-9].json')):
        en = J(f'script/en/{f.name}')
        for msg in J(f'script/ja/{f.name}'):
            e = en.get(msg['id'])
            if e and msg['text'].strip():
                m.setdefault(norm(msg['text']), e)
    for t in ('combo', 'chat'):
        en = J(f'script/en/{t}.json')
        for k, v in J(f'script/ja/{t}.json').items():
            if k in en and isinstance(v, str):
                m.setdefault(norm(v), en[k])
    return m


def skills():
    ja, en = J('script/ja/skills.json')['names'], J('script/en/skills.json')['names']
    return sorted(((norm(v['ja']), en[k]) for k, v in ja.items() if k in en and len(norm(v['ja'])) > 1),
                  key=lambda x: -len(x[0]))


def main():
    path = ROOT / 'script/en/music.json'
    en = J('script/en/music.json')
    if sys.argv[1:2] == ['--merge']:
        n, ids, bad = 0, J('script/ja/music.json')['voice'], []
        for f in sys.argv[2:]:      # the todo TSV with column 5 filled, or plain `id<TAB>en` files
            for line in Path(f).read_text('utf-8').splitlines():
                row = line.split('\t')
                if row[0] == 'id' or not line.strip():
                    continue
                assert len(row) in (2, 5) and row[0] in ids, row
                if row[-1].strip():
                    t = row[-1].strip().replace('⏎', '\n')
                    rows = t.split('\n') if '\n' in t else textwrap.wrap(t, 22)    # as musictext.patch
                    if len(rows) > 3 or any(len(r) > 22 for r in rows):
                        bad.append(row)
                    en['voice'][row[0]] = t
                    n += 1
        if bad:
            sys.exit('over 3 rows x 22 letters:\n' + '\n'.join('\t'.join(r) for r in bad))
        en['voice'] = dict(sorted(en['voice'].items()))
        path.write_text(json.dumps(en, ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
        print('merged', n)
        return
    ja = J('script/ja/music.json')
    k, sk = known(), skills()
    rows = ['id\towner\tja\thint\ten']
    for vid, text in ja['voice'].items():
        if vid in en['voice']:
            continue
        hint = k.get(norm(text)) or ' / '.join(f'{j}={e}' for j, e in sk if j in norm(text))
        rows.append('\t'.join([vid, en['names'].get(vid[:3], ja['names'].get(vid[:3], '')),
                               text.replace('\n', '⏎'), hint.replace('\n', '⏎').replace('\t', ' '), '']))
    out = ROOT / 'work/tl/music_todo.tsv'
    out.write_text('\n'.join(rows) + '\n', 'utf-8')
    print(len(rows) - 1, 'lines ->', out)


if __name__ == '__main__':
    main()
