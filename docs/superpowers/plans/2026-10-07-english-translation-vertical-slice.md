# English Translation Vertical Slice: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task by task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The opening scenario file `(1,10,2)` (prologue and opening fight, 1,504 dialogue messages) plays in English in melonDS, built by one command from a clean Japanese ROM.

**Architecture:**
- Python tools in `tools/`, one responsibility per file:
  - `lz11`: compression.
  - `pak`: the archive.
  - `glyphs`: English text to game bytes and widths.
  - `scenario`: the script format.
  - `font`: NFTR glyph injection.
  - `validate`: translation checks.
  - `build`: the pipeline.
- Untouched archive leaves are copied byte for byte. Changed leaves are re-stored as literal-only LZ11.
- English is stored as standard full-width code points (U+FF01–FF5E plus a few symbols) and drawn by proportional Latin glyphs added to every dialogue-size NFTR font.

**Tech stack:** Python 3.12, `ndspy` (ROM I/O), `Pillow` (one-off glyph generation only), `xdelta3` (installed via scoop), melonDS (playtesting, done by the user).

**Spec:** `docs/superpowers/specs/2026-10-07-english-translation-vertical-slice-design.md`. Read its "Known facts" section first; it documents every binary format used here.

## Global Constraints

- Platform: Windows 10, Git Bash. The venv interpreter is `.venv/Scripts/python`. Run every command from the repo root.
- Never commit the ROM, `work/`, `out/`, `*.nds` or `*.pak`. `.gitignore` already covers them.
- The input ROM is the single `rom/*.nds` (SHA-1 `f1e62ff0ff4406d361f6856530f9f550bedcea20`). Outputs are `out/tmgk-en.nds` and `out/tmgk-en.xdelta`.
- Tests are plain `assert` scripts with no framework. Each test file runs with `.venv/Scripts/python tests/test_<x>.py` and prints `ok <name>` per test. Tests that need the ROM print `skip` when it is absent.
- Untouched leaves are copied byte for byte and never recompressed. Changed leaves keep their original entry flag, and `flag 1` means literal-only LZ11. Every stored blob is padded to 4 bytes.
- Translation style: keep the Japanese flavor.
  - Honorifics stay (-kun, -san, -senpai).
  - Given name first: Tatsuma Hiyuu.
  - Anime romanization: Kyouichi, Daigo.
  - Technique names are romanized, with an English gloss where it helps.
- English text is ASCII only, plus the name tokens `{pm}`, `{pn}`, `{pa}`, `{prNN}`. `~` and `\` are not supported.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. **Compact PAK overflow.** A leaf inside a compact PAK (16-bit offsets) grows past 64 KiB. Expected: `pak.build` raises `ValueError` naming the PAK path, never truncates silently. Tested in Task 2.
2. **Odd script bytes.** Script files contain `\r\r\n` endings, undecodable lines and trailing junk after the end markers. Expected: those bytes come back unchanged, including when a neighboring message is translated. Tested in Task 5.
3. **Typographic or non-ASCII LLM output.** Curly quotes, `…`, dashes, kana or `~` in English text. Expected: typographic characters are normalized to ASCII, and anything else is rejected with an error. Tested in Task 4.
4. **Name tokens.** `{pm}`, `{pn}` or `{prNN}` dropped, added or misspelled in a translation. Expected: `validate.py` reports the message id. Tested in Task 8.
5. **Text too long for the box.** A single word wider than a row, or text needing more than `MAX_ROWS` rows. Expected: an error with the message id, never an overflowing box. Tested in Tasks 4 and 8.

---

## File Structure

```
requirements.txt          ndspy, pillow
tools/lz11.py             LZ11 decompress (optional output limit) + literal-only compress
tools/pak.py              parse/build nested PAK; read/write leaf by path; iterate leaves
tools/build.py            ROM -> patched ROM -> xdelta; load() helper used by tests
tools/glyphs.py           English -> game bytes (full-width code points), widths, word wrap, latin.txt loader
tools/make_latin.py       one-off: render ASCII glyphs from a TTF into font/latin.txt
tools/scenario.py         parse scenario scripts into messages, insert translations, CLI extract/speakers
tools/font.py             NFTR: render glyph cell, add glyphs + CMAP block, lookup, patch all dialogue fonts
tools/validate.py         check text/en/*.json against text/ja + glossary; exit 1 on problems
font/latin.txt            ASCII-art Latin stroke glyphs (hand-editable)
glossary.json             speakers + terms (JA -> EN) + style notes
text/ja/sNNN.json         extracted source messages (generated, committed)
text/en/sNNN.json         {"sNNN-0001": "English", ...}
tests/util.py             sys.path setup, run(), has_rom(), cached main.pak bytes
tests/test_lz11.py, test_pak.py, test_glyphs.py, test_scenario.py, test_font.py, test_validate.py
```

---

### Task 1: Project setup and LZ11

**Files:**
- Create: `requirements.txt`, `tools/lz11.py`, `tests/util.py`, `tests/test_lz11.py`

**Interfaces:**
- Produces:
  - `lz11.decompress(b: bytes, limit: int | None = None) -> bytes`: when `limit` is given, stops after that many output bytes.
  - `lz11.compress(data: bytes) -> bytes`
  - `util.run(ns: dict)`, `util.has_rom() -> bool`, `util.main_pak() -> bytes`, `util.ROOT: Path`

- [ ] **Step 1: Create the venv and requirements**

`requirements.txt`:
```
ndspy
pillow
```
Run: `python -m venv .venv && .venv/Scripts/pip install -r requirements.txt`
Expected: both packages install.

- [ ] **Step 2: Write `tests/util.py`**

```python
import functools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))


def run(ns):
    for name, fn in list(ns.items()):
        if name.startswith('test_') and callable(fn):
            fn()
            print('ok', name)


def has_rom():
    return any((ROOT / 'rom').glob('*.nds'))


@functools.cache
def main_pak():
    import build
    rom, _ = build.load()
    return bytes(rom.getFileByName('main.pak'))
```

- [ ] **Step 3: Write the failing test `tests/test_lz11.py`**

```python
import util
import lz11


def test_roundtrip():
    for data in [b'a', b'hello world' * 100, bytes(range(256)) * 3]:
        assert lz11.decompress(lz11.compress(data)) == data


def test_backref():
    # 'a','b' literals, then a 4-byte backref at distance 2 -> 'ababab'
    blob = b'\x11\x06\x00\x00' + bytes([0x20]) + b'ab' + bytes([0x30, 0x01])
    assert lz11.decompress(blob) == b'ababab'


def test_limit():
    assert lz11.decompress(lz11.compress(b'RTFN' + bytes(1000)), 4) == b'RTFN'


def test_rejects_non_lz11():
    try:
        lz11.decompress(b'\x10\x00\x00\x00')
        assert False
    except ValueError:
        pass


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 4: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_lz11.py`
Expected: `ModuleNotFoundError: No module named 'lz11'`

- [ ] **Step 5: Implement `tools/lz11.py`**

```python
"""Nintendo LZ11 (first byte 0x11, u24 decompressed size)."""


def decompress(b: bytes, limit: int | None = None) -> bytes:
    if b[0] != 0x11:
        raise ValueError('not LZ11')
    n = int.from_bytes(b[1:4], 'little')
    if limit is not None:
        n = min(n, limit)
    out = bytearray()
    i = 4
    while len(out) < n:
        flags = b[i]
        i += 1
        for bit in range(8):
            if len(out) >= n:
                break
            if not flags & (0x80 >> bit):
                out.append(b[i])
                i += 1
                continue
            t = b[i] >> 4
            if t == 0:
                length = (((b[i] & 0xF) << 4) | (b[i + 1] >> 4)) + 0x11
                disp = (((b[i + 1] & 0xF) << 8) | b[i + 2]) + 1
                i += 3
            elif t == 1:
                length = (((b[i] & 0xF) << 12) | (b[i + 1] << 4) | (b[i + 2] >> 4)) + 0x111
                disp = (((b[i + 2] & 0xF) << 8) | b[i + 3]) + 1
                i += 4
            else:
                length = t + 1
                disp = (((b[i] & 0xF) << 8) | b[i + 1]) + 1
                i += 2
            for _ in range(length):
                out.append(out[-disp])
    return bytes(out[:n])


def compress(data: bytes) -> bytes:
    # ponytail: literal-only LZ11 (~12.5% bigger than raw); write a real matcher if ROM space runs out
    if not 0 < len(data) < 1 << 24:
        raise ValueError('LZ11 needs 1..16M bytes')
    out = bytearray(b'\x11' + len(data).to_bytes(3, 'little'))
    for i in range(0, len(data), 8):
        out.append(0)
        out += data[i:i + 8]
    return bytes(out)
```

- [ ] **Step 6: Run the tests and confirm they pass**

Run: `.venv/Scripts/python tests/test_lz11.py`
Expected: `ok test_roundtrip`, `ok test_backref`, `ok test_limit`, `ok test_rejects_non_lz11`

- [ ] **Step 7: Commit**

```bash
git add requirements.txt tools/lz11.py tests/util.py tests/test_lz11.py
git commit -m "Add LZ11 codec and test helpers

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 2: PAK archive

**Files:**
- Create: `tools/pak.py`, `tools/build.py` (only `load()` for now), `tests/test_pak.py`

**Interfaces:**
- Consumes: `lz11.decompress`, `lz11.compress`
- Produces:
  - `pak.Entry(flag: int, hash: int, data: Pak | bytes)`
  - `pak.Pak(flags: int, hash: int, pad: bytes, entries: list[Entry], tail: bytes)`
  - `pak.parse(b) -> Pak`, `pak.build(p: Pak) -> bytes`
  - `pak.entry(p, path: tuple[int, ...]) -> Entry`
  - `pak.read(p, path) -> bytes` (decompressed), `pak.write(p, path, data: bytes)`
  - `pak.leaves(p) -> Iterator[tuple[tuple[int, ...], Entry]]`
  - `build.load() -> tuple[ndspy.rom.NintendoDSRom, pak.Pak]`, `build.rom_path() -> Path`

- [ ] **Step 1: Write the failing test `tests/test_pak.py`**

```python
import util
import lz11
import pak
from pak import Entry, Pak


def sample():
    inner = Pak(0x10, 0x1234, b'\0\0\0', [Entry(0, 1, b'abcd')], b'')
    return Pak(0, 0x99, b'', [Entry(0, 2, inner), Entry(1, 3, lz11.compress(b'hi') + b'\0')], b'')


def test_synthetic_roundtrip():
    raw = pak.build(sample())
    assert pak.build(pak.parse(raw)) == raw
    p = pak.parse(raw)
    assert pak.read(p, (0, 0)) == b'abcd'
    assert pak.read(p, (1,)) == b'hi'


def test_write_grows_and_keeps_flag():
    p = pak.parse(pak.build(sample()))
    pak.write(p, (1,), b'hello there')
    pak.write(p, (0, 0), b'xyz')
    q = pak.parse(pak.build(p))
    assert pak.read(q, (1,)) == b'hello there' and pak.entry(q, (1,)).flag == 1
    assert pak.entry(q, (0, 0)).data == b'xyz\0'          # raw leaf padded to 4
    assert len(pak.entry(q, (1,)).data) % 4 == 0


def test_compact_overflow_raises():
    inner = Pak(0x10, 0, b'', [Entry(0, 1, b'x' * 0x10000)], b'')
    try:
        pak.build(Pak(0, 0, b'', [Entry(0, 0, inner)], b''))
        assert False
    except ValueError as e:
        assert '(0,)' in str(e)


def test_rom_roundtrip():
    if not util.has_rom():
        print('skip'); return
    raw = util.main_pak()
    p = pak.parse(raw)
    assert pak.build(p) == raw
    assert pak.read(p, (1, 10, 2)).startswith(b'/1\r\n')
    assert sum(1 for _ in pak.leaves(p)) == 61397


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 2: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_pak.py`
Expected: `ModuleNotFoundError: No module named 'pak'`

- [ ] **Step 3: Implement `tools/pak.py`**

```python
"""Custom nested PAK archive (main.pak).

Header: 'PAK\\0', u16 flags, u16 count, u32 hash, then
  normal  (flags & 0x10 == 0): u32 data_start; entries at 0x10, 9 bytes: u8 flag, u32 hash, u32 end
  compact (flags & 0x10):      u16 data_start; entries at 0x0E, 7 bytes: u8 flag, u32 hash, u16 end
Offsets are relative to the PAK start; entry i spans [previous end or data_start, end).
Entry flag 1 = payload is LZ11. A payload starting with 'PAK\\0' is a nested PAK.
"""
import struct
from dataclasses import dataclass

import lz11

MAGIC = b'PAK\0'


@dataclass
class Entry:
    flag: int
    hash: int
    data: 'Pak | bytes'      # nested Pak, or the stored (possibly compressed) bytes


@dataclass
class Pak:
    flags: int
    hash: int
    pad: bytes               # bytes between the entry table and data_start
    entries: list
    tail: bytes              # bytes after the last entry


def _layout(flags):
    """(entry format, entry size, data_start format, entry table offset)"""
    return ('<BIH', 7, '<H', 14) if flags & 0x10 else ('<BII', 9, '<I', 16)


def parse(b) -> Pak:
    b = memoryview(b)
    flags, count, h = struct.unpack_from('<HHI', b, 4)
    fmt, size, start_fmt, head = _layout(flags)
    start, = struct.unpack_from(start_fmt, b, 12)
    pad = bytes(b[head + size * count:start])
    entries = []
    for i in range(count):
        flag, eh, end = struct.unpack_from(fmt, b, head + size * i)
        blob = b[start:end]
        entries.append(Entry(flag, eh, parse(blob) if blob[:4] == MAGIC else bytes(blob)))
        start = end
    return Pak(flags, h, pad, entries, bytes(b[start:]))


def build(p: Pak, path=()) -> bytes:
    fmt, size, start_fmt, head = _layout(p.flags)
    blobs = [build(e.data, path + (i,)) if isinstance(e.data, Pak) else e.data
             for i, e in enumerate(p.entries)]
    start = head + size * len(p.entries) + len(p.pad)
    limit = 0xFFFF if p.flags & 0x10 else 0xFFFFFFFF
    table = bytearray()
    end = start
    for i, (e, blob) in enumerate(zip(p.entries, blobs)):
        end += len(blob)
        if end > limit:
            raise ValueError(f'compact PAK at {path} overflows 16-bit offset at entry {i}')
        table += struct.pack(fmt, e.flag, e.hash, end)
    return b''.join([MAGIC, struct.pack('<HHI', p.flags, len(p.entries), p.hash),
                     struct.pack(start_fmt, start), table, p.pad, *blobs, p.tail])


def entry(p: Pak, path) -> Entry:
    for i in path[:-1]:
        p = p.entries[i].data
    return p.entries[path[-1]]


def read(p: Pak, path) -> bytes:
    e = entry(p, path)
    return lz11.decompress(e.data) if e.flag == 1 else e.data


def write(p: Pak, path, data: bytes):
    e = entry(p, path)
    blob = lz11.compress(data) if e.flag == 1 else data
    e.data = blob + bytes(-len(blob) % 4)


def leaves(p: Pak, path=()):
    for i, e in enumerate(p.entries):
        if isinstance(e.data, Pak):
            yield from leaves(e.data, path + (i,))
        else:
            yield path + (i,), e
```

- [ ] **Step 4: Implement `load()` in `tools/build.py`**

```python
"""ROM -> patched ROM -> xdelta.  Usage: .venv/Scripts/python tools/build.py"""
from pathlib import Path

import ndspy.rom

import pak

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'out'


def rom_path() -> Path:
    roms = sorted((ROOT / 'rom').glob('*.nds'))
    if not roms:
        raise SystemExit('put the Japanese ROM in rom/')
    return roms[0]


def load():
    rom = ndspy.rom.NintendoDSRom.fromFile(str(rom_path()))
    return rom, pak.parse(rom.getFileByName('main.pak'))
```

- [ ] **Step 5: Run the tests and confirm they pass**

Run: `.venv/Scripts/python tests/test_pak.py`
Expected: four `ok` lines. `test_rom_roundtrip` takes up to about a minute.

- [ ] **Step 6: Commit**

```bash
git add tools/pak.py tools/build.py tests/test_pak.py
git commit -m "Add nested PAK parser/builder with byte-identical round-trip

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 3: No-op build and boot check (manual gate)

**Files:**
- Modify: `tools/build.py` (add `main()`)

**Interfaces:**
- Consumes: `build.load`, `pak.build`
- Produces: the `.venv/Scripts/python tools/build.py` command, which writes `out/tmgk-en.nds` and `out/tmgk-en.xdelta`.

- [ ] **Step 1: Add `main()` to `tools/build.py`**

Append:
```python
import subprocess


def main():
    rom, p = load()
    rom.setFileByName('main.pak', pak.build(p))
    OUT.mkdir(exist_ok=True)
    out = OUT / 'tmgk-en.nds'
    rom.saveToFile(str(out))
    subprocess.run(['xdelta3', '-e', '-f', '-s', str(rom_path()), str(out),
                    str(OUT / 'tmgk-en.xdelta')], check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Run the build**

Run: `.venv/Scripts/python tools/build.py`
Expected: `wrote ...out/tmgk-en.nds`, and `out/tmgk-en.xdelta` exists.

- [ ] **Step 3: Install melonDS**

Run: `scoop bucket add games; scoop install games/melonds`
If scoop has no package, download the Windows build from https://melonds.kuribo64.net and unzip it to `C:/tools/melonDS`. It runs without BIOS files thanks to its built-in FreeBIOS.

- [ ] **Step 4: User boot check (gate)**

Ask the user to open `out/tmgk-en.nds` in melonDS, start New Game and play to the first dialogue.
- **Pass:** the game boots and behaves exactly like the original.
- **Fail:** stop and debug before continuing. Likely suspects: ndspy ROM save, or the ROM header size.

- [ ] **Step 5: Commit**

```bash
git add tools/build.py
git commit -m "Add build command producing ROM and xdelta

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 4: English glyph mapping, widths and wrap

**Files:**
- Create: `tools/make_latin.py`, `font/latin.txt` (generated), `tools/glyphs.py`, `tests/test_glyphs.py`

**Interfaces:**
- Produces:
  - `glyphs.Glyph(rows: list[str], advance: int)`
  - `glyphs.LATIN: dict[str, Glyph]`: keys are the ASCII characters `' '`…`'}'` except `\`.
  - `glyphs.TOKEN`: regex for `{pm}`, `{pn}`, `{pa}`, `{prNN}`.
  - `glyphs.normalize(text) -> str`
  - `glyphs.game_char(c: str) -> str`: the Unicode char the font patch draws for ASCII `c`.
  - `glyphs.encode(text) -> bytes`: Shift-JIS bytes for the script. Tokens become `pm`, `pn`, …
  - `glyphs.width(text, table=None) -> int`: pixels.
  - `glyphs.wrap(text, max_px, table=None) -> list[str]`
  - `glyphs.FW_PX = 12`

- [ ] **Step 1: Write `tools/make_latin.py` and generate `font/latin.txt`**

```python
"""One-off: render ASCII glyphs from a TTF into font/latin.txt (stroke pixels only; font.py adds the shadow).
Usage: .venv/Scripts/python tools/make_latin.py C:/Windows/Fonts/tahoma.ttf 11"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CELL_H, BASELINE, MAX_W = 12, 10, 11   # strokes sit above row 10; shadow needs 1 spare column
OUT = Path(__file__).resolve().parent.parent / 'font' / 'latin.txt'


def main(ttf, size):
    f = ImageFont.truetype(ttf, int(size))
    out = ['# =<ascii hex> <advance px>, then 12 rows of stroke pixels (#). Edit freely.']
    for code in range(0x20, 0x7E):
        c = chr(code)
        if c == '\\':
            continue
        img = Image.new('1', (24, CELL_H), 0)
        ImageDraw.Draw(img).text((0, BASELINE), c, font=f, fill=1, anchor='ls')
        px = img.load()
        cols = [x for x in range(24) if any(px[x, y] for y in range(CELL_H))]
        if not cols:
            rows, adv = ['.'] * CELL_H, 4
        else:
            x0, x1 = cols[0], min(cols[-1], cols[0] + MAX_W - 1)
            rows = [''.join('#' if px[x, y] else '.' for x in range(x0, x1 + 1)) for y in range(CELL_H)]
            adv = x1 - x0 + 3          # ink + 1px shadow + 1px gap
        out.append(f'={code:02x} {adv}')
        out += rows
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text('\n'.join(out) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main(*sys.argv[1:3])
```
Run: `.venv/Scripts/python tools/make_latin.py C:/Windows/Fonts/tahoma.ttf 11`
Expected: `wrote ...font/latin.txt`. Open it and check that `A` and `g` look like letters. Capitals should be about 8–9 rows tall, with every stroke above row index 10 except descenders. If they are too big or too small, rerun with size 10 or 12.

- [ ] **Step 2: Write the failing test `tests/test_glyphs.py`**

```python
import util
import glyphs
from glyphs import Glyph

T = {chr(c): Glyph(['.'] * 12, 5) for c in range(0x20, 0x7E)}   # every char 5px wide


def test_encode_letters_space_and_tokens():
    assert glyphs.encode('Hi {pm}!') == 'Ｈｉ＿'.encode('cp932') + b'pm' + '！'.encode('cp932')


def test_encode_specials():
    assert glyphs.encode("-'\"") == '\u2010\u2019\u201d'.encode('cp932')


def test_normalize_typography():
    assert glyphs.encode('It’s “ok”… — fine') == glyphs.encode('It\'s "ok"... -- fine')


def test_unsupported_raises():
    for bad in ['a~b', 'back\\slash', 'あ']:
        try:
            glyphs.encode(bad)
            assert False, bad
        except ValueError:
            pass


def test_width_and_tokens():
    assert glyphs.width('abc', T) == 15
    assert glyphs.width('{pm}', T) == 48
    assert glyphs.width('{pr02}', T) == 84


def test_wrap():
    assert glyphs.wrap('aaa bbb ccc', 35, T) == ['aaa bbb', 'ccc']
    assert glyphs.wrap('aa\nbb', 100, T) == ['aa', 'bb']


def test_wrap_word_too_wide():
    try:
        glyphs.wrap('a' * 10, 20, T)
        assert False
    except ValueError:
        pass


def test_latin_file_complete():
    expected = {chr(c) for c in range(0x20, 0x7E)} - {'\\'}
    assert set(glyphs.LATIN) == expected
    assert all(len(g.rows) == 12 for g in glyphs.LATIN.values())


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 3: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_glyphs.py`
Expected: `ModuleNotFoundError: No module named 'glyphs'`

- [ ] **Step 4: Implement `tools/glyphs.py`**

```python
"""English text -> game bytes, widths and word wrap.

Latin letters are stored as standard full-width code points (U+FF01-FF5E plus a few symbols),
which the engine already converts from Shift-JIS; font.py draws proportional glyphs for them.
Lowercase ASCII inside a script text line is a control code, so it is only emitted for name tokens.
"""
import re
from dataclasses import dataclass
from pathlib import Path

LATIN_TXT = Path(__file__).resolve().parent.parent / 'font' / 'latin.txt'
FW_PX = 12
TOKEN = re.compile(r'\{(pr\d+|pm|pn|pa)\}')
_SPLIT = re.compile(r'(\{(?:pr\d+|pm|pn|pa)\})')
NAME_PX = {'pm': 4 * FW_PX, 'pn': 4 * FW_PX, 'pa': 4 * FW_PX}  # ponytail: assumes names <= 4 chars
PR_PX = 7 * FW_PX                                              # ponytail: longest cast name is 7 chars
SPECIAL = {' ': '\uff3f', '-': '\u2010', "'": '\u2019', '"': '\u201d'}
UNSUPPORTED = set('~\\')        # their SJIS<->Unicode mapping differs between tables
NORMALIZE = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '—': '--', '–': '-',
                           '…': '...', '\u00a0': ' '})


@dataclass
class Glyph:
    rows: list
    advance: int


def load_latin(path=LATIN_TXT) -> dict:
    out = {}
    lines = path.read_text().splitlines()
    i = 0
    while i < len(lines):
        if not lines[i].startswith('='):
            i += 1
            continue
        code, adv = lines[i][1:].split()
        rows = lines[i + 1:i + 13]
        if len(rows) != 12 or len({len(r) for r in rows}) != 1 or len(rows[0]) > 11:
            raise ValueError(f'latin.txt: bad glyph {code}')
        out[chr(int(code, 16))] = Glyph(rows, int(adv))
        i += 13
    return out


LATIN = load_latin() if LATIN_TXT.exists() else {}


def normalize(text: str) -> str:
    return text.translate(NORMALIZE)


def game_char(c: str) -> str:
    if c in SPECIAL:
        return SPECIAL[c]
    if '!' <= c <= '}' and c not in UNSUPPORTED:
        return chr(0xFF00 + ord(c) - 0x20)
    raise ValueError(f'unsupported character {c!r}')


def encode(text: str) -> bytes:
    out = bytearray()
    for part in _SPLIT.split(normalize(text)):
        m = TOKEN.fullmatch(part)
        out += m.group(1).encode('ascii') if m else ''.join(map(game_char, part)).encode('cp932')
    return bytes(out)


def width(text: str, table=None) -> int:
    table = table or LATIN
    px = 0
    for part in _SPLIT.split(normalize(text)):
        m = TOKEN.fullmatch(part)
        if m:
            px += NAME_PX.get(m.group(1), PR_PX)
            continue
        for c in part:
            if c not in table:
                raise ValueError(f'unsupported character {c!r}')
            px += table[c].advance
    return px


def wrap(text: str, max_px: int, table=None) -> list:
    rows = []
    for para in normalize(text).split('\n'):
        row = ''
        for word in para.split():
            cand = f'{row} {word}' if row else word
            if width(cand, table) <= max_px:
                row = cand
                continue
            if not row or width(word, table) > max_px:
                raise ValueError(f'word too wide for row: {word!r}')
            rows.append(row)
            row = word
        rows.append(row)
    return rows
```

- [ ] **Step 5: Run the tests and confirm they pass**

Run: `.venv/Scripts/python tests/test_glyphs.py`
Expected: eight `ok` lines.

- [ ] **Step 6: Commit**

```bash
git add tools/make_latin.py tools/glyphs.py font/latin.txt tests/test_glyphs.py
git commit -m "Add Latin glyph table, English encoder, width and wrap

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 5: Scenario script parse, insert and extract

**Files:**
- Create: `tools/scenario.py`, `tests/test_scenario.py`, `text/ja/*.json` (generated)
- Modify: `tools/build.py` (insert translations)

**Interfaces:**
- Consumes: `pak.leaves`, `pak.read`, `pak.write`, `glyphs.encode`, `glyphs.width`, `glyphs.wrap`, `glyphs.FW_PX`
- Produces:
  - `scenario.Message(id, kind, first, last, speaker, text, end, eol)`. `kind` is `'dialog' | 'narration' | 'caption'`. `text` has rows joined by `\n`, ruby written as `漢字《よみ》` and name variables as `{pm}`.
  - `scenario.parse(data: bytes, sid: str) -> list[Message]`
  - `scenario.encode(m: Message, en: str, speakers: dict) -> list[bytes]`: lines without CRLF. Raises `ValueError` or `KeyError`.
  - `scenario.insert(data, sid, en: dict, speakers: dict) -> bytes`
  - `scenario.scripts(p) -> Iterator[tuple[path, sid, bytes]]`
  - `scenario.insert_all(p, text_dir: Path, speakers: dict)`
  - Constants `ROW_PX = 252`, `MAX_ROWS = 2`, `TAG_EXTRA_PX = 24`.
  - CLI: `.venv/Scripts/python tools/scenario.py extract` and `... speakers s002`.

- [ ] **Step 1: Write the failing test `tests/test_scenario.py`**

```python
import util
import glyphs
import scenario

SAMPLE = ('/1\r\nw90\r\n'
          '[ 男生徒Ａ ]―――どうやら、r\r\n'
          '　　　　　　逃げねェで来たようだな。wc\r\n'
          'fi新宿区―――中央公園foc\r\n'
          '（ドサッ）wc\r\n'
          '[ 京一 ]lpm(タイショー)、pr02だ。wc_\r\r\n'
          '_').encode('cp932') + b'\r\n\x81\r\n'       # trailing undecodable line
SPEAKERS = {'男生徒Ａ': 'Student A', '京一': 'Kyouichi'}


def test_parse():
    ms = scenario.parse(SAMPLE, 's999')
    assert [m.kind for m in ms] == ['dialog', 'caption', 'narration', 'dialog']
    a, cap, nar, k = ms
    assert (a.id, a.speaker, a.first, a.last, a.end) == ('s999-0001', '男生徒Ａ', 2, 3, 'wc')
    assert a.text == '―――どうやら、\n逃げねェで来たようだな。'
    assert cap.text == '新宿区―――中央公園'
    assert nar.text == '（ドサッ）' and nar.speaker is None
    assert k.text == '{pm}《タイショー》、{pr02}だ。' and k.end == 'wc_' and k.eol == '\r'


def test_insert_noop_is_identical():
    assert scenario.insert(SAMPLE, 's999', {}, SPEAKERS) == SAMPLE


def test_insert_translation_keeps_neighbors():
    out = scenario.insert(SAMPLE, 's999', {'s999-0001': 'So you showed up.',
                                           's999-0004': '{pn}, this is {pr02}.'}, SPEAKERS)
    lines = out.split(b'\r\n')
    assert lines[2] == b'[ ' + glyphs.encode('Student A') + b' ]' + glyphs.encode('So you showed up.') + b'wc'
    assert lines[3] == 'fi新宿区―――中央公園foc'.encode('cp932')
    assert lines[5].endswith(b'wc_\r') and b'pn' in lines[5] and b'pr02' in lines[5]
    assert out.endswith(b'_\r\n\x81\r\n')


def test_two_rows_use_r_and_indent():
    m = scenario.parse(SAMPLE, 's999')[0]
    lines = scenario.encode(m, 'First row.\nSecond row.', SPEAKERS)
    assert len(lines) == 2 and lines[0].endswith(b'r') and lines[1].startswith('\u3000'.encode('cp932'))
    assert lines[1].endswith(b'wc')


def test_too_long_raises():
    m = scenario.parse(SAMPLE, 's999')[0]
    try:
        scenario.encode(m, 'word ' * 200, SPEAKERS)
        assert False
    except ValueError as e:
        assert 's999-0001' in str(e)


def test_rom_scripts():
    if not util.has_rom():
        print('skip'); return
    import pak
    p = pak.parse(util.main_pak())
    found = {sid: scenario.parse(data, sid) for _, sid, data in scenario.scripts(p)}
    assert len(found) == 106
    assert sum(m.kind == 'dialog' for m in found['s002']) == 1504
    for sid, ms in found.items():                         # message line ranges are ordered and disjoint
        assert all(a.last < b.first for a, b in zip(ms, ms[1:])), sid


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 2: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_scenario.py`
Expected: `ModuleNotFoundError: No module named 'scenario'`

- [ ] **Step 3: Implement `tools/scenario.py`**

```python
"""Scenario scripts: PAK (1,10) leaves without NUL bytes (106 files). Shift-JIS, CRLF lines.

Dialogue:  '[ speaker ]row1r' CRLF '<full-width-space indent>row2wc'
  a row ending in 'r' continues on the next line; the message ends with wc / wc_ / wNc.
Narration: a line starting with a non-ASCII char and no tag.  Caption: 'fi<text>foc'.
Inline codes: l<base>(<reading>) ruby; pm / pn / pa / prNN name variables.
Some lines end in '\\r\\r\\n'; that extra '\\r' is kept as Message.eol.
"""
import json
import math
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import glyphs
import pak

SCRIPTS = (1, 10)
ROW_PX = 21 * glyphs.FW_PX     # widest Japanese row is 21 full-width columns, tag included
MAX_ROWS = 2
TAG_EXTRA_PX = 24              # '[ ' and ' ]' as half-width ASCII; confirmed in the Task 7 spike
FW_SPACE = '\u3000'
TAG = re.compile(r'\[ (.*?) \]')
END = re.compile(r'(wc_?|w\d+c)$')
RUBY = re.compile(r'l([^(]+)\(([^)]*)\)')
VAR = re.compile(r'pr\d+|pm|pn|pa')


@dataclass
class Message:
    id: str
    kind: str           # dialog | narration | caption
    first: int          # line range [first, last]
    last: int
    speaker: str | None
    text: str
    end: str            # terminator code of the last row
    eol: str            # '\r' if the last line ended in '\r\r\n'


def _display(s):
    return VAR.sub(lambda m: '{%s}' % m.group(0), RUBY.sub(r'\1《\2》', s))


def _lines(data):
    out = []
    for b in data.split(b'\r\n'):
        eol = '\r' if b.endswith(b'\r') else ''
        try:
            out.append((b[:len(b) - len(eol)].decode('cp932'), eol))
        except UnicodeDecodeError:
            out.append((None, eol))
    return out


def parse(data: bytes, sid: str) -> list:
    lines = _lines(data)
    msgs = []
    i = 0
    while i < len(lines):
        s, eol = lines[i]
        mid = f'{sid}-{len(msgs) + 1:04d}'
        if s and s.startswith('fi') and s.endswith('foc') and not s.isascii():
            msgs.append(Message(mid, 'caption', i, i, None, _display(s[2:-3]), '', eol))
        elif s and (s.startswith('[ ') or s[0] > '\x7f'):
            tag = TAG.match(s)
            rows = [s[tag.end():] if tag else s]
            first = i
            while rows[-1].endswith('r') and i + 1 < len(lines) and lines[i + 1][0] is not None:
                rows[-1] = rows[-1][:-1]
                i += 1
                rows.append(lines[i][0].lstrip(FW_SPACE))
            e = END.search(rows[-1])
            end = e.group(0) if e else ''
            rows[-1] = rows[-1][:len(rows[-1]) - len(end)]
            msgs.append(Message(mid, 'dialog' if tag else 'narration', first, i,
                                tag.group(1) if tag else None, '\n'.join(map(_display, rows)),
                                end, lines[i][1]))
        i += 1
    return msgs


def encode(m: Message, en: str, speakers: dict) -> list:
    if m.kind == 'caption':
        return [b'fi' + glyphs.encode(en) + b'foc' + m.eol.encode()]
    tag, indent = b'', 0
    if m.kind == 'dialog':
        name = speakers[m.speaker]
        tag = b'[ ' + glyphs.encode(name) + b' ]'
        indent = math.ceil((glyphs.width(name) + TAG_EXTRA_PX) / glyphs.FW_PX)
    try:
        rows = glyphs.wrap(en, ROW_PX - indent * glyphs.FW_PX)
    except ValueError as e:
        raise ValueError(f'{m.id}: {e}') from None
    if len(rows) > MAX_ROWS:
        raise ValueError(f'{m.id}: needs {len(rows)} rows, box holds {MAX_ROWS}')
    out = []
    for k, row in enumerate(rows):
        head = tag if k == 0 else (FW_SPACE * indent).encode('cp932')
        tail = b'r' if k < len(rows) - 1 else (m.end + m.eol).encode()
        out.append(head + glyphs.encode(row) + tail)
    return out


def insert(data: bytes, sid: str, en: dict, speakers: dict) -> bytes:
    lines = data.split(b'\r\n')
    for m in reversed(parse(data, sid)):
        if m.id in en:
            lines[m.first:m.last + 1] = encode(m, en[m.id], speakers)
    return b'\r\n'.join(lines)


def scripts(p):
    for path, _ in pak.leaves(p):
        if path[:2] == SCRIPTS and len(path) == 3:
            data = pak.read(p, path)
            if b'\0' not in data:                 # odd leaves are NUL-heavy flow bytecode
                yield path, f's{path[2]:03d}', data


def insert_all(p, text_dir: Path, speakers: dict):
    for path, sid, data in scripts(p):
        f = text_dir / 'en' / f'{sid}.json'
        if f.exists():
            pak.write(p, path, insert(data, sid, json.loads(f.read_text('utf-8')), speakers))


def _cli():
    import build
    _, p = build.load()
    if sys.argv[1] == 'extract':
        out = build.ROOT / 'text' / 'ja'
        out.mkdir(parents=True, exist_ok=True)
        for _, sid, data in scripts(p):
            msgs = [asdict(m) for m in parse(data, sid)]
            (out / f'{sid}.json').write_text(json.dumps(msgs, ensure_ascii=False, indent=1), 'utf-8')
        print('wrote', out)
    elif sys.argv[1] == 'speakers':
        sid = sys.argv[2]
        data = next(d for _, s, d in scripts(p) if s == sid)
        names = {}
        for m in parse(data, sid):
            if m.speaker:
                names[m.speaker] = names.get(m.speaker, 0) + 1
        for n, c in sorted(names.items(), key=lambda kv: -kv[1]):
            print(c, n)


if __name__ == '__main__':
    _cli()
```

- [ ] **Step 4: Run the tests and confirm they pass**

Run: `.venv/Scripts/python -X utf8 tests/test_scenario.py`
Expected: six `ok` lines.

If `test_rom_scripts` finds a count other than 106 scripts or 1,504 dialogue messages in `s002`, print the paths and inspect them. Do not change the expected numbers until you understand the difference.

- [ ] **Step 5: Extract the Japanese text**

Run: `.venv/Scripts/python -X utf8 tools/scenario.py extract`
Expected: `wrote ...text/ja` with 106 files. Spot-check `text/ja/s002.json`: the first dialogue speaker should be `男生徒Ａ`.

- [ ] **Step 6: Wire insertion into `tools/build.py`**

Add `import json` and `import scenario` at the top. In `main()`, insert these lines before `rom.setFileByName(...)`:
```python
    glossary = json.loads((ROOT / 'glossary.json').read_text('utf-8'))
    scenario.insert_all(p, ROOT / 'text', glossary['speakers'])
```
Create `glossary.json`:
```json
{
 "speakers": {},
 "terms": {},
 "notes": "Keep Japanese flavor: honorifics (-kun/-san/-senpai), given name first (Tatsuma Hiyuu), anime romanization (Kyouichi, Daigo). Technique names romanized, English gloss when helpful."
}
```

- [ ] **Step 7: Run the build and confirm it still works**

Run: `.venv/Scripts/python tools/build.py`
Expected: `wrote ...`. There are no translations yet, so `main.pak` is unchanged.

- [ ] **Step 8: Commit**

```bash
git add tools/scenario.py tools/build.py tests/test_scenario.py glossary.json text/ja
git commit -m "Add scenario script parser/inserter and extracted Japanese text

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 6: NFTR font patch

**Files:**
- Create: `tools/font.py`, `tests/test_font.py`
- Modify: `tools/build.py` (patch fonts)

**Interfaces:**
- Consumes: `glyphs.LATIN`, `glyphs.game_char`, `pak.leaves`, `pak.read`, `pak.write`, `lz11.decompress(b, limit)`
- Produces:
  - `font.render(rows: list[str], cell_w: int, cell_h: int) -> bytes`: a 2bpp cell with the game's drop shadow.
  - `font.info(x) -> (cell_w, cell_h, glyph_count)`
  - `font.add_glyphs(x: bytes, new: dict[int, tuple[bytes, int, int, int]]) -> bytes`: each new entry maps a Unicode code to `(bitmap, left, glyph_width, advance)`.
  - `font.lookup(x, code) -> int | None`, `font.glyph(x, i) -> bytes`, `font.widths(x, i) -> tuple`
  - `font.patch_all(p) -> list[path]`

- [ ] **Step 1: Write the failing test `tests/test_font.py`**

```python
import util
import font


def test_render_shadow():
    # stroke=1, shadow right/below=2, diagonal-only=3; 2bpp MSB-first
    assert font.render(['#.', '..'], 4, 2) == bytes([0x60, 0xB0])


def test_add_glyphs_real_font():
    if not util.has_rom():
        print('skip'); return
    import pak
    p = pak.parse(util.main_pak())
    x = pak.read(p, (0, 6, 216))
    w, h, n = font.info(x)
    assert (w, h, n) == (12, 12, 3664)
    bm = font.render(['###'] * 12, w, h)
    y = font.add_glyphs(x, {0xFF21: (bm, 0, 4, 5), 0x2010: (bm, 0, 4, 5)})
    assert font.info(y)[2] == n + 2
    assert font.lookup(y, 0x2010) == n and font.lookup(y, 0xFF21) == n + 1
    assert font.glyph(y, n + 1) == bm and font.widths(y, n + 1) == (0, 4, 5)
    for c in (0x3042, ord('京'), 0x3000):                 # existing glyphs untouched
        assert font.lookup(y, c) == font.lookup(x, c) is not None
        assert font.glyph(y, font.lookup(y, c)) == font.glyph(x, font.lookup(x, c))
    assert int.from_bytes(y[8:12], 'little') == len(y)


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 2: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_font.py`
Expected: `ModuleNotFoundError: No module named 'font'`

- [ ] **Step 3: Implement `tools/font.py`**

```python
"""Add proportional Latin glyphs to the 12px dialogue NFTR fonts.

NFTR: 'RTFN', u32 file size @8, u16 header size @0xC, u16 block count @0xE, then blocks
[magic, u32 size, ...]. FINF @0x10 holds pointers (block start + 8) to CGLP @+0x10, CWDH @+0x14,
CMAP @+0x18. CGLP: cell w @+8, h @+9, u16 bytes/glyph @+0xA, 2bpp bitmaps @+0x10 (MSB-first).
CWDH: u16 first @+8, last @+0xA, u32 next @+0xC, 3 bytes/glyph @+0x10 (left, glyph width, advance).
CMAP: u16 first @+8, last @+0xA, u16 type @+0xC, u32 next @+0x10, data @+0x14. Codes are Unicode.
"""
import struct

import glyphs
import lz11
import pak

STROKE, SHADOW, CORNER = 1, 2, 3     # palette indices used by the game's glyphs (stroke + drop shadow)


def _pad(b):
    return bytearray(b) + bytes(-len(b) % 4)


def _blocks(x):
    hs, n = struct.unpack_from('<HH', x, 0xC)
    p, out = hs, []
    for _ in range(n):
        size, = struct.unpack_from('<I', x, p + 4)
        out.append([bytes(x[p:p + 4]), bytearray(x[p:p + size])])
        p += size
    return bytes(x[:hs]), out


def _block(x, magic):
    _, blocks = _blocks(x)
    return next(b for t, b in blocks if t == magic)


def info(x):
    cglp, cwdh = _block(x, b'PLGC'), _block(x, b'HDWC')
    return cglp[8], cglp[9], struct.unpack_from('<H', cwdh, 0xA)[0] + 1


def glyph(x, i):
    cglp = _block(x, b'PLGC')
    cs, = struct.unpack_from('<H', cglp, 0xA)
    return bytes(cglp[0x10 + i * cs:0x10 + (i + 1) * cs])


def widths(x, i):
    return tuple(_block(x, b'HDWC')[0x10 + 3 * i:0x13 + 3 * i])


def render(rows, cell_w, cell_h):
    h, w = len(rows), len(rows[0])

    def ink(x, y):
        return 0 <= y < h and 0 <= x < w and rows[y][x] == '#'

    px = [STROKE if ink(x, y) else SHADOW if ink(x - 1, y) or ink(x, y - 1)
          else CORNER if ink(x - 1, y - 1) else 0
          for y in range(cell_h) for x in range(cell_w)]
    px += [0] * (-len(px) % 4)
    return bytes(px[i] << 6 | px[i + 1] << 4 | px[i + 2] << 2 | px[i + 3] for i in range(0, len(px), 4))


def lookup(x, code):
    p, = struct.unpack_from('<I', x, 0x10 + 0x18)
    while p:
        b = p - 8
        first, last, typ = struct.unpack_from('<HHH', x, b + 8)
        nxt, = struct.unpack_from('<I', x, b + 0x10)
        d = b + 0x14
        if first <= code <= last:
            if typ == 0:
                return struct.unpack_from('<H', x, d)[0] + code - first
            if typ == 1:
                g, = struct.unpack_from('<H', x, d + 2 * (code - first))
                if g != 0xFFFF:
                    return g
            else:
                for k in range(struct.unpack_from('<H', x, d)[0]):
                    c, g = struct.unpack_from('<HH', x, d + 2 + 4 * k)
                    if c == code:
                        return g
        p = nxt
    return None


def add_glyphs(x, new):
    head, blocks = _blocks(x)
    tags = [t for t, _ in blocks]
    finf, cglp, cwdh = (blocks[tags.index(t)][1] for t in (b'FNIF', b'PLGC', b'HDWC'))
    cs, = struct.unpack_from('<H', cglp, 0xA)
    first, last = struct.unpack_from('<HH', cwdh, 8)
    if first != 0:
        raise ValueError('expected a single CWDH block covering all glyphs')
    n = last + 1
    codes = sorted(new)
    cglp[:] = _pad(cglp[:0x10 + n * cs] + b''.join(new[c][0] for c in codes))
    cwdh[:] = _pad(cwdh[:0x10 + 3 * n] + b''.join(bytes(new[c][1:]) for c in codes))
    struct.pack_into('<H', cwdh, 0xA, n + len(codes) - 1)
    cmap = _pad(b'PAMC' + bytes(4) + struct.pack('<HHHHIH', 0, 0xFFFF, 2, 0, 0, len(codes))
                + b''.join(struct.pack('<HH', c, n + k) for k, c in enumerate(codes)))
    old_cmaps = [b for t, b in blocks if t == b'PAMC']
    blocks.append([b'PAMC', cmap])
    offs, p = [], len(head)
    for _, b in blocks:
        struct.pack_into('<I', b, 4, len(b))
        offs.append(p)
        p += len(b)
    ptr = {id(b): o + 8 for (_, b), o in zip(blocks, offs)}
    struct.pack_into('<III', finf, 0x10, ptr[id(cglp)], ptr[id(cwdh)], ptr[id(cmap)])
    chain = [cmap] + old_cmaps                 # ours is searched first, then the original chain
    for a, b in zip(chain, chain[1:] + [None]):
        struct.pack_into('<I', a, 0x10, ptr[id(b)] if b is not None else 0)
    hdr = bytearray(head)
    struct.pack_into('<I', hdr, 8, p)
    struct.pack_into('<H', hdr, 0xE, len(blocks))
    return bytes(hdr) + b''.join(b for _, b in blocks)


def patch_all(p):
    """Add the Latin glyphs to every dialogue-size font (cell width 12, >= 1000 glyphs).
    Fonts inside compact PAKs are skipped: literal-only LZ11 would overflow their 16-bit offsets."""
    done = []
    for path, e in pak.leaves(p):
        parent = pak.entry(p, path[:-1]).data if len(path) > 1 else p
        head = lz11.decompress(e.data, 4) if e.flag == 1 else e.data[:4]
        if head != b'RTFN':
            continue
        x = pak.read(p, path)
        w, h, n = info(x)
        if w != 12 or n < 1000:
            continue
        if parent.flags & 0x10:
            print('skipped font in compact PAK:', path)   # ponytail: needs a real LZ11 matcher if it matters
            continue
        new = {ord(glyphs.game_char(c)): (render(g.rows, w, h), 0, len(g.rows[0]) + 1, g.advance)
               for c, g in glyphs.LATIN.items()}
        pak.write(p, path, add_glyphs(x, new))
        done.append(path)
    return done
```

- [ ] **Step 4: Run the tests and confirm they pass**

Run: `.venv/Scripts/python -X utf8 tests/test_font.py`
Expected: `ok test_render_shadow`, `ok test_add_glyphs_real_font`

- [ ] **Step 5: Wire font patching into `tools/build.py`**

Add `import font`. In `main()`, insert this before the `scenario.insert_all` line:
```python
    print('patched fonts:', font.patch_all(p))
```
Run: `.venv/Scripts/python tools/build.py`
Expected: `skipped font in compact PAK: (2, 14, 1)`, then 11 patched font paths including `(0, 6, 216)`, then `wrote ...`.

- [ ] **Step 6: Commit**

```bash
git add tools/font.py tools/build.py tests/test_font.py
git commit -m "Add NFTR Latin glyph injection to dialogue fonts

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 7: Font and insertion spike (manual gate)

This task decides whether path A works, meaning the renderer honors NFTR advance widths. It changes no code unless an outcome below says so.

- [ ] **Step 1: Write the spike translations**

In `text/ja/s002.json`, find the first three messages with `"kind": "dialog"` (speakers `男生徒Ａ`/`男生徒Ｂ`). Create `text/en/s002.json`, replacing the ids with the real ones:
```json
{
 "s002-XXXX": "Hello, Tatsuma. The quick brown fox jumps over the lazy dog.",
 "s002-YYYY": "Pack my box with five dozen liquor jugs! Is this second row lined up under the first one?",
 "s002-ZZZZ": "AV Wa To 'quote' \"double\" (1234567890) - ok?"
}
```
In `glossary.json`, set `"speakers": {"男生徒Ａ": "Student A", "男生徒Ｂ": "Student B", "男生徒Ｃ": "Student C"}`.

- [ ] **Step 2: Build**

Run: `.venv/Scripts/python tools/build.py`
Expected: `wrote ...`

- [ ] **Step 3: User checks in melonDS**

Ask the user to start New Game and reach the opening fight (after the intro movie), take screenshots of the three messages and report:

| Observation | Meaning / action |
|---|---|
| Crash or freeze | PAK/LZ11 storage problem. Test with only the font patch, then with only the text patch, to isolate it. |
| Japanese still shown at that scene | `s002` is not this scene. Search `text/ja` for the shown line and redo Step 1 with the right file. |
| Latin shown, proportional and readable | **Path A works.** Continue. |
| Latin shown but each letter in a 12 px cell | The renderer ignores advance widths. **Stop.** Write a follow-up plan for path B (digraphs) or C (armips VWF). |
| Boxes/tofu instead of letters | The dialogue uses a font that wasn't patched: the skipped `(2,14,1)` (needs a real LZ11 matcher in `lz11.compress`), the 12×14 one, or the arm9 font. Find which, then extend `patch_all`. |
| Text overflows the right edge, or row 2 is misaligned | Adjust `ROW_PX` or `TAG_EXTRA_PX` in `scenario.py` from the screenshot. If the tag shows in a separate nameplate rather than inline, set `TAG_EXTRA_PX = 0` and make `indent = 0`. |
| A glyph looks wrong (too tall or clipped) | Edit `font/latin.txt` by hand, or rerun `make_latin.py` with another size. |

- [ ] **Step 4: Record the outcome and commit**

Add a `## Spike result (date)` section to the end of the spec: what was seen, and any constant changes.
- Path A works: delete `text/en/s002.json` (the real translation replaces it in Task 9), then commit the spec, glossary and any constant or glyph tweaks.
- Path A fails: commit the spec note, and stop here.

```bash
git add docs glossary.json tools font
git commit -m "Record font/insertion spike result

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 8: Translation validator

**Files:**
- Create: `tools/validate.py`, `tests/test_validate.py`

**Interfaces:**
- Consumes: `scenario.Message`, `scenario.encode`, `glyphs.TOKEN`
- Produces:
  - `validate.check(ja: list[dict], en: dict, speakers: dict) -> list[str]`: problems, each prefixed with the message id.
  - CLI: `.venv/Scripts/python tools/validate.py` prints problems and exits 1 if there are any, otherwise prints `ok N messages`.

- [ ] **Step 1: Write the failing test `tests/test_validate.py`**

```python
import util
import validate

JA = [{'id': 's999-0001', 'kind': 'dialog', 'first': 2, 'last': 3, 'speaker': '京一',
       'text': '{pm}、行くぜ。', 'end': 'wc', 'eol': ''}]
SP = {'京一': 'Kyouichi'}


def test_clean():
    assert validate.check(JA, {'s999-0001': "Let's go, {pm}."}, SP) == []


def test_token_mismatch():
    probs = validate.check(JA, {'s999-0001': "Let's go."}, SP)
    assert len(probs) == 1 and probs[0].startswith('s999-0001') and 'token' in probs[0]


def test_unknown_id_speaker_and_overflow():
    assert 'unknown id' in validate.check(JA, {'s999-0099': 'x'}, SP)[0]
    assert 'speaker' in validate.check(JA, {'s999-0001': '{pm}!'}, {})[0]
    assert 'rows' in validate.check(JA, {'s999-0001': '{pm} ' + 'word ' * 200}, SP)[0]


def test_bad_char():
    assert 'unsupported' in validate.check(JA, {'s999-0001': '{pm} ~'}, SP)[0]


if __name__ == '__main__':
    util.run(globals())
```

- [ ] **Step 2: Run it and confirm it fails**

Run: `.venv/Scripts/python tests/test_validate.py`
Expected: `ModuleNotFoundError: No module named 'validate'`

- [ ] **Step 3: Implement `tools/validate.py`**

```python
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
    for f in sorted((ROOT / 'text' / 'en').glob('*.json')):
        en = json.loads(f.read_text('utf-8'))
        ja = json.loads((ROOT / 'text' / 'ja' / f.name).read_text('utf-8'))
        problems += check(ja, en, speakers)
        total += len(en)
    print('\n'.join(problems) or f'ok {total} messages')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
```

- [ ] **Step 4: Run the tests and confirm they pass**

Run: `.venv/Scripts/python -X utf8 tests/test_validate.py`
Expected: four `ok` lines.

- [ ] **Step 5: Commit**

```bash
git add tools/validate.py tests/test_validate.py
git commit -m "Add translation validator

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 9: Glossary v0 and translating s002

This is a process task. The executor (Claude, in-session) translates, and the user reviews.

**Files:**
- Modify: `glossary.json`
- Create: `text/en/s002.json`

- [ ] **Step 1: List the speakers**

Run: `.venv/Scripts/python -X utf8 tools/scenario.py speakers s002`
Expected: speaker names with counts.

- [ ] **Step 2: Fill in `glossary.json`**

- Add an EN name for every listed speaker. Keep names short; tag width eats row space.
- Main cast:
  - 京一: Kyouichi
  - 醍醐: Daigo
  - 美里 / 葵: Misato / Aoi
  - 小蒔: Komaki
  - 緋勇 / 龍麻: Hiyuu / Tatsuma
- Add terms: 真神学園 → Magami Academy, 新宿 → Shinjuku, 旧校舎 → Old School Building. Also add the emotion names used by the emotion-input system: 愛 → Love, 喜 → Joy, 悲 → Sorrow, 怒 → Anger, 友 → Friendship, 冷 → Cold, 悩 → Worry, 同 → Sympathy.
- Show the glossary to the user and apply their corrections before translating.

- [ ] **Step 3: Translate in batches of about 150 messages**

For each batch:
1. Read the next slice of `text/ja/s002.json`.
2. Write the English into `text/en/s002.json`, keyed by id, keeping every existing entry.

Rules:
- Translate the meaning, not word for word, but keep the Japanese flavor (Global Constraints).
- Keep every `{pm}`/`{pn}`/`{pa}`/`{prNN}` token. `{pm}{pn}` (full name) becomes `{pn} {pm}`.
- Drop ruby; the reading `《…》` is context only.
- Captions (kind `caption`) are place names: "Shinjuku -- Central Park".
- Aim for about 75 characters per message (two rows). Rewrite tighter rather than overflow.
- Use plain ASCII. `...` for ellipses, `--` for dashes.
- Use the speaker's character voice consistently. Kyouichi is a brash delinquent and drops endings; Daigo is a gruff, formal-ish big guy; Misato is polite and gentle.

- [ ] **Step 4: Validate after every batch**

Run: `.venv/Scripts/python -X utf8 tools/validate.py`
Expected: `ok N messages`. Fix every reported id before starting the next batch.

- [ ] **Step 5: Commit after every batch**

```bash
git add glossary.json text/en/s002.json
git commit -m "Translate s002 messages <first id>-<last id>

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

- [ ] **Step 6: Coverage check**

Run:
```bash
.venv/Scripts/python -X utf8 -c "import json; ja=json.load(open('text/ja/s002.json',encoding='utf-8')); en=json.load(open('text/en/s002.json',encoding='utf-8')); print(len(ja), len(en), [m['id'] for m in ja if m['id'] not in en][:20])"
```
Expected: both counts equal and the list empty.

---

### Task 10: Build, playtest and fix

- [ ] **Step 1: Build**

Run: `.venv/Scripts/python -X utf8 tools/validate.py && .venv/Scripts/python tools/build.py`
Expected: `ok … messages`, then `wrote …`.

- [ ] **Step 2: User playtest**

Ask the user to play from New Game to the end of the `s002` content in melonDS and report, with screenshots where possible:
- crashes
- overflowing or clipped text
- bad line breaks
- untranslated Japanese
- awkward lines, quoted by message text

- [ ] **Step 3: Fix and rebuild**

For each report:
- Edit `text/en/s002.json`, `glossary.json`, or the constants and glyphs.
- Rerun validate and build.
- Repeat Step 2 until the user confirms the done criteria: all `s002` dialogue, speaker names and captions are in English, with no crash and no overflow.

- [ ] **Step 4: Final commit**

```bash
git add text glossary.json tools font docs
git commit -m "Vertical slice: s002 playable in English

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```
`out/tmgk-en.xdelta` is the distributable patch for the slice. It is not committed.

---

## Amendment (2026-10-08): path B, digraph glyphs

The spike showed the dialogue renderer uses a fixed 12 px pitch, so path A fails. The user chose path B. These tasks replace the per-letter Latin glyphs. Tasks 8–10 stay as written.

### Task 7B-1: 6 px letter source and pair encoder (`glyphs.py`)
- `make_latin.py default` renders Pillow's built-in 6 px bitmap font into `font/latin.txt`: ink at most 5 px wide, baseline at row 9, all printable ASCII 0x20–0x7E. The file stays hand-editable.
- Text is laid out in letter pairs. Each segment between name tokens is padded to an even length with a space. One pair maps to one code point.
- Code points come from `POOL`: the JIS level-2 kanji in cp932 order, minus `RESERVED` (codes that any patched font already maps). They are assigned on first use into `PAIRS` (pair → char).
- `width(text)` is 12 px × ceil(len/2) per segment, plus the token widths. `wrap` and `encode` keep their signatures.
- Tests: pair packing and padding around tokens; the same pair always gets the same code; reserved codes are skipped; every printable ASCII character is encodable; widths are exact.

### Task 7B-2: pair glyphs in the fonts (`font.py`) and build order
- `font.codes(x) -> set[int]` returns every code a font maps.
- `font.used_codes(p)` is the union of those codes across the dialogue fonts. The build sets `glyphs.RESERVED` from it **before** inserting text.
- `patch_all(p)` adds one 12×12 glyph per `PAIRS` entry: left letter in columns 0–5, right letter in columns 6–11, the game's drop shadow, widths `(0, 12, 12)`. It no longer adds per-letter glyphs.
- Build order: reserve codes, insert text (this assigns the pairs), then patch the fonts.
- If the compact PAK `(2,14)` overflows, convert it to the normal PAK layout, after a boot test.
- Tests: a pair glyph is rendered and looked up in a real font; Japanese lookups are unchanged; pair codes never collide with codes a font already maps.

### Task 7B-3: spike re-check (automated)
- DeSmuME `--play-movie` reaches the first dialogue at about 100 s; take a screenshot there. It should show readable pairs at a 6 px letter pitch, `【Student A】`, row 2 aligned under row 1, and nothing past the right edge.
- Then set `MAX_ROWS` from the result: 2, or 3 if the 3-row probe fits.
