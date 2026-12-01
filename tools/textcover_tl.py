"""Text coverage for scenario messages: which script/en lines no QA run ever drew.

    .venv/Scripts/python -X utf8 tools/textcover_tl.py [LOGDIR ..] [--waive F] [--out work/qa/textcover]

LOGDIRs (default work/qa/warp and work/qa/scenes) hold runs whose log.txt has tools/debug/glyphlog.lua lines
("G <frame> <code> .."; warp.py runs add it). Each message's English is encoded as the build does (build.patch
assigns the pair codes), and it counts as shown when its first K codes (K <= 8, up to the first name token) appear
in a row in a run's glyph stream (typed text logs one code per 4 frames; a 3K window let common pairs match
thousands of unseen lines). Lines that open with the same 16 letters count together. Writes OUT/shown.tsv and OUT/missing.tsv (id, script, English);
exit 1 while any missing id is not in the waive file (TSV: id<TAB>reason).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
K = 8


def prefix(en: str) -> list:
    """First K glyph codes (UTF-16) of the message's first non-empty row, as the build encodes it (glyphs.PAIRS set)."""
    import glyphs
    for row in en.split('\n'):
        b = glyphs.encode(row)
        codes, i = [], 0
        while i < len(b) and len(codes) < K:
            if b[i] < 0x80:          # name token text ({pm}..): drawn as the player's name, skip it
                if codes:
                    break
                i += 1
                continue
            codes.append(ord(b[i:i + 2].decode('cp932')))   # the game looks glyphs up by UTF-16 (PUA F040 -> E000)
            i += 2
        if codes:
            return codes
    return []


def stream(log: Path) -> list:
    out = []
    for line in log.read_text('utf-8', errors='replace').splitlines():
        p = line.split()
        if len(p) > 2 and p[0] == 'G':
            out += [int(c, 16) for c in p[2:]]
    return out


def found(codes: list, s: list, where: dict) -> bool:
    if len(codes) == 1:
        return codes[0] in where
    n = len(codes)
    return any(s[i:i + n] == codes for i in where.get(codes[0], ()))


def selftest():
    s = [1, 9, 2, 3, 9, 4]
    where = {c: [i for i, x in enumerate(s) if x == c] for c in set(s)}
    assert found([2, 3, 9], s, where) and not found([1, 2, 3], s, where) and found([9], s, where)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dirs', nargs='*', default=[str(ROOT / 'work/qa/warp'), str(ROOT / 'work/qa/scenes')])
    ap.add_argument('--waive', default=str(ROOT / 'work/qa/textcover/waive.tsv'))
    ap.add_argument('--out', default=str(ROOT / 'work/qa/textcover'))
    a = ap.parse_args()
    selftest()
    import build
    rom, p = build.load()
    build.patch(p)
    msgs = {}
    for f in sorted((ROOT / 'script/en').glob('s[0-9][0-9][0-9].json')):
        for mid, en in json.loads(f.read_text('utf-8')).items():
            c = prefix(en) if en.strip() else []
            if c:
                msgs[mid] = (f.stem, en, c)
    logs = [l for d in a.dirs for l in Path(d).glob('*/log.txt')]
    shown = set()
    for log in logs:
        s = stream(log)
        if not s:
            continue
        where = {}
        for i, c in enumerate(s):
            where.setdefault(c, []).append(i)
        shown |= {m for m, (_, _, c) in msgs.items() if m not in shown and found(c, s, where)}
    waived = set()
    if Path(a.waive).exists():
        waived = {l.split('\t')[0] for l in Path(a.waive).read_text('utf-8').splitlines() if l.strip()}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    row = lambda m: f'{m}\t{msgs[m][0]}\t' + msgs[m][1].replace('\n', ' / ')
    (out / 'shown.tsv').write_text(''.join(row(m) + '\n' for m in sorted(shown)), 'utf-8')
    missing = sorted(set(msgs) - shown)
    (out / 'missing.tsv').write_text(''.join(row(m) + '\n' for m in missing), 'utf-8')
    left = [m for m in missing if m not in waived]
    print(f'{len(logs)} logs, {len(msgs)} messages: {len(shown)} shown, {len(missing)} missing, '
          f'{len(left)} not waived -> {out}')
    sys.exit(1 if left else 0)


if __name__ == '__main__':
    main()
