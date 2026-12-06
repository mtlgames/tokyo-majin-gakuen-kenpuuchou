"""Print how scenario.encode wraps script lines: rows as drawn, '--' between pages, row width in cells.

    python -X utf8 tools/rows.py s012-0642 s074-0433 ..
"""
import json
import sys
from pathlib import Path

import glyphs
import scenario
import validate

ROOT = Path(__file__).resolve().parent.parent

if __name__ == '__main__':
    speakers = validate.speakers()
    for mid in sys.argv[1:]:
        sid = mid.split('-')[0]
        m = scenario.Message(**next(x for x in json.loads((ROOT / 'script/ja' / f'{sid}.json').read_text('utf-8'))
                                    if x['id'] == mid))
        en = json.loads((ROOT / 'script/en' / f'{sid}.json').read_text('utf-8'))[mid]
        tag = scenario.tag_width(m, speakers)
        print(f'{mid} [{m.speaker}] budget {(scenario.ROW_PX - tag) / glyphs.FW_PX:g} cells  ja {m.text!r}')
        for k, row in enumerate(scenario.wrap_rows(m, en, tag)):
            print(('  --\n' if k and k % scenario.MAX_ROWS == 0 else '') + f'  {glyphs.width(row) / glyphs.FW_PX:4g} {row}')
