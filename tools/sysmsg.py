"""System dialogs (battle confirmations, warnings, hints): PAK (2,9,6,36), 267 slots of 80 bytes, one
Shift-JIS line each (NUL padded), three slots per dialog, each line centred in 21 cells with U+3000.
English comes from script/sysmsg_en.txt ("N | line1 | line2 | line3"), letter pairs as in dialogue; `%s` is
filled in by the game (a number, one cell).
"""
from pathlib import Path

import glyphs

PATH = (2, 9, 6, 36)
SLOT, CELLS, ICON = 80, 21, 3
SRC = Path(__file__).resolve().parent.parent / 'script' / 'sysmsg_en.txt'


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
        part += glyphs.PAD * (len(part) % 2)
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


def patch(p):
    import pak
    old = bytearray(pak.read(p, PATH))
    assert len(old) == 267 * SLOT and old[SLOT:2 * SLOT].split(b'\0')[0].decode('cp932').strip('　') \
        == 'この位置でよろしいですか？', 'system dialog table moved'
    bad = []
    for n, rows in load().items():
        for k, text in enumerate(rows):
            s = 3 * n + k
            jp = old[s * SLOT:(s + 1) * SLOT].split(b'\0')[0].decode('cp932').strip('　')
            # Yes/No buttons sit on a blank JP row: text there hides under them (dialog 87)
            if not jp and text:
                bad.append(f'{n}: row {k + 1} is blank in the Japanese')
            line = encode_line(text, glyphs.pair_code) if text else '　'.encode('cp932') * CELLS
            assert len(line) < SLOT
            old[s * SLOT:(s + 1) * SLOT] = line.ljust(SLOT, b'\0')
    assert not bad, 'sysmsg_en.txt: ' + '; '.join(bad)
    pak.write(p, PATH, bytes(old))


if __name__ == '__main__':
    for n, rows in load().items():
        for t in rows:
            encode_line(t, lambda pr: '亜')
    assert encode_line('%s AP!', lambda pr: '亜').count(b'%s') == 1
    print(len(load()), 'dialogs ok')
