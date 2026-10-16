"""System dialogs (battle confirmations, warnings, hints): PAK (2,9,6,36), 267 slots of 80 bytes, one
Shift-JIS line each (NUL padded), three slots per dialog, each line centred in 21 cells with U+3000.
English comes from text/sysmsg_en.txt ("N | line1 | line2 | line3"), letter pairs as in dialogue; `%s` is
filled in by the game (a number, one cell).

Fonts sit at their RAM ceiling: adding the ~50 pairs only these dialogs use to every font crashed the game
before the name screen. Pairs that already have a font glyph (dialogue pairs) keep their code; the others get
codes of their own (SYS) whose glyphs go only into SYS_FONT. Name-only pair
codes can't be reused: the name hook composes those into 16 scratch cells, too few for a dialog."""
from pathlib import Path

import glyphs

PATH = (2, 9, 6, 36)
SLOT, CELLS, ICON = 80, 21, 3
SRC = Path(__file__).resolve().parent.parent / 'text' / 'sysmsg_en.txt'
SYS_FONT = (2, 14, 1)          # draws these dialogs (title delete prompt checked); glyphs in all 12 other fonts crashed
SYS = {}                       # pair -> code char of the pairs only these dialogs use, set by patch


def load() -> dict:
    out = {}
    for line in SRC.read_text('utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            n, *rows = (s.strip() for s in line.split('|'))
            assert len(rows) == 3, line
            out[int(n)] = rows
    return out


def pairs_of(text: str) -> list:
    out = []
    for part in text.split('%s'):
        part = glyphs.normalize(part)
        part += ' ' * (len(part) % 2)
        out.append([part[i:i + 2] for i in range(0, len(part), 2)])
    return out


def encode_line(text: str, code) -> bytes:
    """-> centred, U+3000-padded Shift-JIS line; code(pair) -> code char."""
    parts = pairs_of(text)
    body = b'%s'.join(b''.join(code(pr).encode('cp932') for pr in part) for part in parts)
    cells = sum(len(part) for part in parts) + len(parts) - 1
    assert cells <= CELLS, f'{text!r}: {cells} cells > {CELLS}'
    pad = '　'.encode('cp932')
    # the warning icon covers the first 3 cells: short lines centre to its right (long hint lines can't)
    lead = ICON + (CELLS - ICON - cells) // 2 if cells <= CELLS - ICON else (CELLS - cells) // 2
    return pad * lead + body + pad * (CELLS - cells - lead)


def patch(p, name_only: dict, taken: set):
    """Run after the name pairs and every other code are allocated (`taken` = codes in use)."""
    import pak
    old = bytearray(pak.read(p, PATH))
    assert len(old) == 267 * SLOT and old[SLOT:2 * SLOT].split(b'\0')[0].decode('cp932').strip('　') \
        == 'この位置でよろしいですか？', 'system dialog table moved'
    used = set(glyphs.PAIRS.values()) | taken
    free = (c for c in glyphs.POOL if ord(c) not in glyphs.RESERVED and c not in used)

    def code(pr):
        if pr in glyphs.PAIRS and pr not in name_only:
            return glyphs.PAIRS[pr]
        if pr not in SYS:
            SYS[pr] = next(free)
        return SYS[pr]

    for n, rows in load().items():
        for k, text in enumerate(rows):
            s = 3 * n + k
            line = encode_line(text, code) if text else '　'.encode('cp932') * CELLS
            assert len(line) < SLOT
            old[s * SLOT:(s + 1) * SLOT] = line.ljust(SLOT, b'\0')
    pak.write(p, PATH, bytes(old))


def font_extra(p) -> dict:
    import font
    return {c: (font.pair_rows(pr), {SYS_FONT}) for pr, c in SYS.items()}


if __name__ == '__main__':
    for n, rows in load().items():
        for t in rows:
            encode_line(t, lambda pr: '亜')
    assert encode_line('%s AP!', lambda pr: '亜').count(b'%s') == 1
    print(len(load()), 'dialogs ok')
