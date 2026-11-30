r"""Story-pass files: work/qa/story/chapters/sNNN[-sMMM][-n].txt, consecutive scenario scripts in story order.

    python -X utf8 tools/story.py      # regenerate after every script edit, then qa_gate.py init

Each line `>> id | speaker | JP` / `EN`; `>>*` marks a line written for the NDS port (work/tl/b*.tsv), the rest
reuse the PS1 English, which had its own story pass (../tokyo-majin-gakuen-kenpuuchou-psx). Scripts are packed into
files of about PART bytes; a script larger than that is split into parts. s000 (developer test script) is skipped.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'work/qa/story/chapters'
PART = 160_000


def flat(s):
    return s.replace('\n', ' / ')


def main():
    new = {ln.split('\t')[0] for f in (ROOT / 'work/tl').glob('b[0-9][0-9][0-9].tsv')
           for ln in f.read_text('utf-8').splitlines() if ln and not ln.startswith('#')}
    blocks = []                                    # (script, lines)
    for f in sorted((ROOT / 'script/ja').glob('s[0-9][0-9][0-9].json')):
        if f.stem == 's000':
            continue
        en = json.loads((ROOT / 'script/en' / f.name).read_text('utf-8'))
        lines = [f'\n## {f.stem}']
        for m in json.loads(f.read_text('utf-8')):
            if not m['text'].strip(' \n　'):
                continue
            sp = m['speaker'] if m['kind'] == 'dialog' and m['speaker'] else f"({m['kind']})"
            mark = '>>*' if m['id'] in new else '>>'
            lines.append(f"{mark} {m['id']} | {sp} | {flat(m['text'])}\n   {flat(en[m['id']]) if m['id'] in en else '(untranslated)'}")
        blocks.append((f.stem, lines))
    for old in OUT.glob('*.txt'):
        old.unlink()
    OUT.mkdir(parents=True, exist_ok=True)
    files, cur, size = [], [], 0
    for stem, lines in blocks:
        n = sum(len(x.encode()) for x in lines)
        if cur and size + n > PART:
            files.append(cur)
            cur, size = [], 0
        if n > PART:                               # one big script: its own parts
            part, psize = [], 0
            for x in lines:
                if psize > PART:
                    files.append([(stem, part)])
                    part, psize = [f'\n## {stem}, continued (earlier part = previous file)'], 0
                part.append(x)
                psize += len(x.encode())
            files.append([(stem, part)])
            continue
        cur.append((stem, lines))
        size += n
    if cur:
        files.append(cur)
    names = []
    for group in files:
        stems = [s for s, _ in group]
        name = stems[0] + (f'-{stems[-1]}' if stems[-1] != stems[0] else '')
        k = sum(1 for x in names if x.split('.')[0].startswith(name))
        if k or sum(1 for g in files if [s for s, _ in g] == stems) > 1:
            name += f'-{k + 1}'
        names.append(name)
        body = [f'# Story file {name}: scripts {", ".join(dict.fromkeys(stems))}'] + [x for _, ls in group for x in ls]
        (OUT / f'{name}.txt').write_text('\n'.join(body) + '\n', 'utf-8', newline='\n')
    print(f'{len(blocks)} scripts, {len(names)} files -> {OUT}')


if __name__ == '__main__':
    import sys
    if sys.argv[1:]:
        sys.exit(__doc__)
    main()
