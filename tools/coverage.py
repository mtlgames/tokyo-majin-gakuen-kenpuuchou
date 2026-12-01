"""Text coverage lint: every string with Japanese in the text export (work/text.tsv, tools/textexport.py) has
English, unless script/keep_jp.txt names it (id, or prefix ending in *, with a reason). Exit 1 otherwise.

    python -X utf8 tools/coverage.py [work/text.tsv]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def keep_list():
    rows = [ln.split('\t') for ln in (ROOT / 'script/keep_jp.txt').read_text('utf-8').splitlines()
            if ln.strip() and not ln.startswith('#')]
    assert all(len(r) == 2 and r[1].strip() for r in rows), 'keep_jp.txt: every row needs id<TAB>reason'
    return [r[0] for r in rows]


def kept(i, keep):
    return any(i.startswith(k[:-1]) if k.endswith('*') else i == k for k in keep)


def missing(rows, keep):
    return [r[0] for r in rows if len(r) >= 4 and r[2].replace('\\n', '').strip(' 　') and not r[3].strip()
            and not kept(r[0], keep)]


def main():
    f = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'work/text.tsv'
    rows = [ln.split('\t') for ln in f.read_text('utf-8').splitlines()]
    bad = missing(rows, keep_list())
    for i in bad[:30]:
        print('no English:', i)
    print(f'coverage: {len(bad)} strings with Japanese and no English' if bad else 'coverage ok')
    return 1 if bad else 0


if __name__ == '__main__':
    assert missing([['a', 'g', 'あ', ''], ['s000-1', 'g', 'あ', ''], ['b', 'g', '　', ''], ['c', 'g', 'あ', 'A']],
                   ['s000-*']) == ['a']
    sys.exit(main())
