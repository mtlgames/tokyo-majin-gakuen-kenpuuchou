"""List messages whose English needs extra pages (D17). Usage: python -X utf8 tools/pages.py [sNNN..] [--count]"""
import json
import sys
from pathlib import Path

import glyphs
import scenario
import validate

ROOT = Path(__file__).resolve().parent.parent


def paged(sid, tags):
    ja = json.loads((ROOT / 'script/ja' / f'{sid}.json').read_text('utf-8'))
    en = json.loads((ROOT / 'script/en' / f'{sid}.json').read_text('utf-8'))
    for m in ja:
        if m['id'] in en and m['kind'] != 'caption':
            try:
                rows = len(scenario.encode(scenario.Message(**m), en[m['id']], tags))
            except ValueError:
                continue
            if rows > scenario.MAX_ROWS:
                yield m['id'], rows


def main(args):
    tags = validate.speakers()
    sids = [a for a in args if a.startswith('s')] or sorted(f.stem for f in (ROOT / 'script/en').glob('s[0-9]*.json'))
    total = 0
    for sid in sids:
        hits = list(paged(sid, tags))
        total += len(hits)
        if '--count' not in args:
            for mid, rows in hits:
                print(mid, rows)
    print(total, 'messages on extra pages')


if __name__ == '__main__':
    main(sys.argv[1:])
