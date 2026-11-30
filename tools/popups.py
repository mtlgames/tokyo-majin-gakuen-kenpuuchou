"""Popup strings: arm9 data (POPUP00 warnings on the party screen, battle and link hints) and the forced-unit line
of the party-screen menu module (0,4,154,12), whose popup shows a name box above it. English comes from
script/en/popups.json {Japanese: English}; `\n` splits the rows, `%s` is a number the game fills in. Each string
is rewritten in place: its room runs to the next 4-byte boundary after its NUL.
"""
import json
from pathlib import Path

import glyphs

SRC = Path(__file__).resolve().parent.parent / 'script' / 'en' / 'popups.json'
ARM9 = (0x02173A48, 0x02173A70, 0x02173AA0, 0x02173B54, 0x02173B78, 0x02173B9C, 0x02173BC4, 0x02173E04,
        0x021785B4, 0x02175F54, 0x02176018)       # string starts (each has a pointer in a literal pool)
MENU, MENU_AT, MENU_JA = (0, 4, 154, 12), 0x69C, 'は強制参加です。'
NAME_BOX = (0, 4, 154, 10)
PARTY = (0, 4, 155)               # party screen module


def load() -> dict:
    return json.loads(SRC.read_text('utf-8'))


def encode(text: str) -> bytes:
    return b'\n'.join(b'%s'.join(glyphs.encode(glyphs.normalize(part)) for part in row.split('%s'))
                      for row in text.split('\n'))


def put(buf: bytearray, o: int, en: dict, used: set):
    end = buf.index(0, o)
    ja = bytes(buf[o:end]).decode('cp932')
    assert ja in en, f'{o:#x}: {ja!r} has no English (string moved?)'
    room = (end + 4) // 4 * 4 - o                  # bytes incl. the NUL
    new = encode(en[ja])
    assert len(new) < room, f'{en[ja]!r}: {len(new)} bytes >= {room}'
    from namehack import log_write
    log_write(buf, o, room, 'popups')
    buf[o:o + room] = new.ljust(room, b'\0')
    used.add(ja)


def patch(p):
    """Patch the menu module; encode every line now so its pairs are assigned before the scratch codes."""
    import pak
    from namehack import asm
    en = load()
    for v in en.values():
        encode(v)
    buf = bytearray(pak.read(p, MENU))
    put(buf, MENU_AT, en, set())
    # name boxes (4 a row, 38 px) 42 px apart from x 36; 8-letter names are 48 px: 51 px apart from x 32
    for o, old, new in ((0x450, 'rsb r4, r4, r4, lsl #3', 'add r4, r4, r4, lsl #4'),   # col * 3 * 7 -> * 3 * 17
                        (0x458, 'lsl r4, r4, #0xd', 'lsl r4, r4, #0xc'),
                        (0x478, 'add r2, r4, #0x24000', 'add r2, r4, #0x20000'),       # box x
                        (0x554, 'add r2, r4, #0x26000', 'add r2, r4, #0x21000')):      # text x
        assert buf[o:o + 4] == asm(old, o), f'menu module {o:#x} moved'
        buf[o:o + 4] = asm(new, o)
    pak.write(p, MENU, bytes(buf))
    pak.write(p, NAME_BOX, wide_box(pak.read(p, NAME_BOX)))
    # party screen cards: the name row is one text drawn twice (left card at x -48 shows column 8, right card at
    # x 160 column 0) with 40 px before the Lv icon; 8-letter names are 48 px, so both move 8 px left. The right
    # card would then show column 8 at x 248: CARD_FMT (namehack) puts the second name at column 9 instead.
    buf = bytearray(pak.read(p, PARTY))
    for o, old, new in ((0x1868, 'sub r2, r2, #0x3b000', 'sub r2, r2, #0x4f000'),    # -48 -> -68
                        (0x1998, 'add r2, r2, #0x95000', 'add r2, r2, #0x8d000')):   # 160 -> 152
        assert buf[o:o + 4] == asm(old, o), f'party module {o:#x} moved'
        buf[o:o + 4] = asm(new, o)
    pak.write(p, PARTY, bytes(buf))


def wide_box(ncgr: bytes) -> bytes:
    """The name box (40x16 inside a 64x32 4bpp OBJ, 1D tiles) stretched to 49 px."""
    head, t = ncgr[:0x30], ncgr[0x30:]
    assert len(t) == 0x400, 'name box sprite changed'
    px = [[t[(y // 8 * 8 + x // 8) * 32 + y % 8 * 4 + x % 8 // 2] >> (x % 2 * 4) & 15 for x in range(64)]
          for y in range(32)]
    assert px[1][39] == 15 and px[1][40] == 0, 'name box not 40 px wide'
    px = [row[:20] + row[20:21] * 9 + row[20:55] for row in px]
    out = bytearray(0x400)
    for y in range(32):
        for x in range(0, 64, 2):
            out[(y // 8 * 8 + x // 8) * 32 + y % 8 * 4 + x % 8 // 2] = px[y][x] | px[y][x + 1] << 4
    return head + bytes(out)


def patch_arm9(data: bytearray):
    en, used = load(), set()
    for a in ARM9:
        put(data, a - 0x02000000, en, used)
    assert used | {MENU_JA} == set(en), f'unused: {set(en) - used - {MENU_JA}}'
