"""Check script/en/*.json against script/ja and glossary.md. Usage: .venv/Scripts/python tools/validate.py"""
import json
import sys
from pathlib import Path

import glyphs
import scenario

ROOT = Path(__file__).resolve().parent.parent


def speakers(path=ROOT / 'glossary.md') -> dict:
    """JP -> EN speaker tags: the first two columns of the glossary's Speakers table."""
    sec = path.read_text('utf-8').split('\n## Speakers\n', 1)[1].split('\n## ', 1)[0]
    rows = [[c.strip() for c in line.strip('|').split('|')] for line in sec.splitlines() if line.startswith('|')]
    return {r[0]: r[1] for r in rows[2:]}             # skip header and |---| rows


def check(ja: list, en: dict, speakers: dict) -> list:
    by_id = {m['id']: m for m in ja}
    problems = []
    for mid, text in en.items():
        m = by_id.get(mid)
        if m is None:
            problems.append(f'{mid}: unknown id')
            continue
        if sorted(glyphs.TOKEN.findall(m['text'])) != sorted(glyphs.TOKEN.findall(text)):
            problems.append(f'{mid}: name tokens differ from Japanese: {glyphs.TOKEN.findall(m["text"])}')
            continue
        if m['speaker'] and m['speaker'] not in speakers:
            problems.append(f'{mid}: speaker {m["speaker"]} missing from glossary.md')
            continue
        try:
            msg = scenario.Message(**m)
            scenario.encode(msg, text, speakers)
            if '\n' in text and m['kind'] == 'dialog':   # an explicit row too wide wraps again (s166-0809, vqa 2026-12-08)
                rows = [r for r in scenario.wrap_rows(msg, text, scenario.tag_width(msg, speakers)) if r]
                if len(rows) > text.count('\n') + 1:
                    problems.append(f'{mid}: explicit row too wide, wraps to {rows}')
        except ValueError as e:
            problems.append(f'{mid}: {e}'.replace(f'{mid}: {mid}: ', f'{mid}: '))
    return problems


def main():
    tags = speakers()
    problems, total = [], 0
    for f in sorted((ROOT / 'script' / 'en').glob('s[0-9]*.json')):
        en = json.loads(f.read_text('utf-8'))
        ja = json.loads((ROOT / 'script' / 'ja' / f.name).read_text('utf-8'))
        problems += check(ja, en, tags)
        total += len(en)
    import encyclopedia
    for k, v in json.loads(encyclopedia.EN.read_text('utf-8')).items():
        try:
            encyclopedia.encode_article(v)
            encyclopedia.row(encyclopedia.list_name(v), encyclopedia.LIST_ROW)
        except (AssertionError, ValueError) as e:
            problems.append(f'encyclopedia {k}: {e}')
        total += 1
    print('\n'.join(problems) or f'ok {total} messages')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
