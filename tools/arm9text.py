"""Japanese strings left in arm9 data (0x02170000-0x02179000; below that only single-glyph tables, the birthplace
table and code bytes that happen to decode). A string here starts 4-aligned after a NUL and has at least two
non-blank characters, one of them Japanese. Strings another tool already rewrites are left out (HANDLED).

script/ja/arm9.json: {"0xADDR": Japanese}. Translating one means moving it into script/en/ui.json (room = to the
next 4-byte boundary after its NUL) or, if longer, a hook; that's phase 6.

    .venv/Scripts/python -X utf8 tools/arm9text.py extract   -> script/ja/arm9.json
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JA = ROOT / 'script' / 'ja' / 'arm9.json'
LO, HI = 0x02170000, 0x02179000
FW = '　'
# after a NUL, or after a pointer's top byte 0x02 (0x021770C8 follows a pointer table)
RUN = re.compile(rb'(?<=[\x00\x02])(?:[\x81-\x9f\xe0-\xef][\x40-\x7e\x80-\xfc]|[\x20-\x7e\n])+(?=\x00)')
# done elsewhere: default names (namehack), honorific formats (namehack FORM_STRINGS)
HANDLED_RANGES = [(0x02170D70, 0x02170D9C), (0x02171A34, 0x02171C70)]


def handled() -> set:
    import popups
    ui = json.loads((ROOT / 'script' / 'en' / 'ui.json').read_text('utf-8'))['arm9']
    return {int(k, 16) for k in ui} | set(popups.ARM9)


def scan(mem: bytes, base: int) -> dict:
    """{address: text} for every candidate string in [LO, HI) of mem (loaded at base)."""
    out = {}
    lo = max(LO - base, 1)
    for m in RUN.finditer(mem, lo - 1, HI - base):
        a = base + m.start()
        if a % 4 or a < LO:
            continue
        try:
            t = m.group().decode('cp932')
        except UnicodeDecodeError:
            continue
        if len(t.replace(FW, '').strip()) >= 2 and any(ord(c) > 0x2FFF and c != FW for c in t):
            out[a] = t
    return out


def arm9_mem(rom) -> tuple:
    """(bytes, base) of the arm9 section holding LO (it ends before HI)."""
    for s in rom.loadArm9().sections:
        if s.ramAddress <= LO < s.ramAddress + len(s.data):
            return bytes(s.data), s.ramAddress
    raise ValueError('no arm9 section covers the string range')


def todo(found: dict) -> dict:
    skip = handled()
    return {a: t for a, t in found.items()
            if a not in skip and not any(lo <= a < hi for lo, hi in HANDLED_RANGES)}


def extract(rom):
    rows = {f'0x{a:08X}': t for a, t in sorted(todo(scan(*arm9_mem(rom))).items())}
    JA.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(rows), 'arm9 strings ->', JA)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[0])
    else:
        sys.exit(__doc__)
