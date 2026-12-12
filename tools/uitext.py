"""Short UI strings rewritten in place: arm9 data and strings inside menu modules (config screen, skill info line,
"none" in equipment slots). script/en/ui.json: {"arm9" | "a/b/c": {"0xADDR_OR_OFFSET": [Japanese, English]}}.
A string's room runs to the next 4-byte boundary after its NUL. A multi-row template (config screen) keeps each
row's cell count, since the game draws values at fixed cells: pad English rows with U+3000 (one cell each).
"""
import json
from pathlib import Path

import glyphs
import pak

SRC = Path(__file__).resolve().parent.parent / 'script' / 'en' / 'ui.json'
WIDE = '　'
ARM9_EXTRA = {}     # same form as ui.json's "arm9"; the marker build (tools/markers.py) fills it


def encode(text: str) -> bytes:
    """Rows of letter pairs; U+3000 stays a full-width space cell. In a row with U+3000 cells an odd segment ends
    in a real space, not glyphs.PAD: PAD advances only 6 px and would pull the later cells left."""
    def seg(s, wide):
        if '%s' in s:                       # printf argument stays ASCII (encode pads the text before it)
            a, b = s.split('%s', 1)
            return seg(a, wide) + b'%s' + seg(b, wide)
        for br in '【】':                    # speaker brackets stay full-width cells (as in combotext/chattext)
            if br in s:
                a, b = s.split(br, 1)
                return seg(a, wide) + br.encode('cp932') + seg(b, wide)
        return glyphs.encode(glyphs.normalize(s + ' ' * (wide and len(s) % 2)))
    return b'\n'.join(WIDE.encode('cp932').join(seg(s, WIDE in row) for s in row.split(WIDE))
                      for row in text.split('\n'))


def put(buf: bytearray, o: int, ja: str, en: str, where: str):
    end = buf.index(0, o)
    old = bytes(buf[o:end]).decode('cp932')
    assert old == ja, f'{where}: found {old!r}, expected {ja!r}'
    new = encode(en)
    if ja.startswith('【') and ja.endswith(WIDE) and '\n' not in ja:
        # Oboro talk: the 2nd row reveals only as many cells as the speaker row has, so keep the JP cell count
        new += WIDE.encode('cp932') * max(0, (len(ja.encode('cp932')) - len(new)) // 2)
    if '\n' in ja:
        for a, b in zip(ja.split('\n'), new.split(b'\n'), strict=True):
            assert len(b) == len(a.encode('cp932')), f'{where}: row {b!r} is not {len(a)} cells'
    room = (end + 4) // 4 * 4 - o
    assert len(new) < room, f'{where}: {en!r} is {len(new)} bytes, room {room}'
    from namehack import log_write
    log_write(buf, o, room, f'uitext {where}')
    buf[o:o + room] = new.ljust(room, b'\0')


def load() -> dict:
    return json.loads(SRC.read_text('utf-8'))


def patch(p):
    """Module strings; run before namehack.reserve_pairs so their pairs are assigned before the scratch codes."""
    for leaf, strings in load().items():
        if leaf == 'types':
            patch_types(p, strings)
            continue
        if leaf == 'arm9':
            for ja, en in strings.values():
                encode(en)
            continue
        path = tuple(int(x) for x in leaf.split('/'))
        buf = bytearray(pak.read(p, path))
        for at, (ja, en) in strings.items():
            put(buf, int(at, 16), ja, en, f'{leaf} {at}')
        pak.write(p, path, bytes(buf))


TYPES = (0, 6, 228)     # equipment type names (shop panel): 12-byte records, u8 id, name in bytes 1-8 (NUL-padded)


def patch_types(p, names: dict):
    buf = bytearray(pak.read(p, TYPES))
    for o in range(0, len(buf), 12):
        ja = bytes(buf[o + 1:o + 9]).rstrip(b'\0').decode('cp932')
        new = encode(names[ja])
        assert len(new) <= 8, f'type {ja}: {names[ja]!r} is {len(new)} bytes > 8'
        buf[o + 1:o + 9] = new.ljust(8, b'\0')
    pak.write(p, TYPES, bytes(buf))


def patch_arm9(data: bytearray):
    import arm9text                                # D16 covers the unmeasured leftovers (script/ja/arm9.json) only
    leftovers = {int(a, 16) for a in json.loads(arm9text.JA.read_text('utf-8'))}
    for at, (ja, en) in load()['arm9'].items():   # D16: English no wider than the Japanese (bytes = width units)
        assert int(at, 16) not in leftovers or len(encode(en)) <= len(ja.encode('cp932')), \
            f'arm9 {at}: {en!r} is wider than {ja!r}'
    for at, (ja, en) in {**ARM9_EXTRA, **load()['arm9']}.items():
        put(data, int(at, 16) - 0x02000000, ja, en, f'arm9 {at}')
