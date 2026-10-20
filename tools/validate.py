"""Check text/en/*.json against text/ja and glossary.json. Usage: .venv/Scripts/python tools/validate.py"""
import json
import sys
from pathlib import Path

import glyphs
import scenario

ROOT = Path(__file__).resolve().parent.parent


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
            problems.append(f'{mid}: speaker {m["speaker"]} missing from glossary.json')
            continue
        try:
            scenario.encode(scenario.Message(**m), text, speakers)
        except ValueError as e:
            problems.append(f'{mid}: {e}'.replace(f'{mid}: {mid}: ', f'{mid}: '))
    return problems


def main():
    speakers = json.loads((ROOT / 'glossary.json').read_text('utf-8'))['speakers']
    problems, total = [], 0
    for f in sorted((ROOT / 'text' / 'en').glob('s*.json')):
        en = json.loads(f.read_text('utf-8'))
        ja = json.loads((ROOT / 'text' / 'ja' / f.name).read_text('utf-8'))
        problems += check(ja, en, speakers)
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
