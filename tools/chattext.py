"""Chat lines (free-time talks with party members): (0, 3, 14, n), 302 leaves of Shift-JIS, CRLF rows.

Each leaf: 4 messages of 3 rows (the opener, then the reply to each of the 3 choices), then the 3 choice words.
A message's first row starts 【speaker】, its other rows are indented with full-width spaces to the text column
(13 empty rows have no indent: "bare" row numbers). script/ja/chat.json: {leaf: {"msgs": [{"speaker", "text" (rows joined by \\n)}],
"choices": [3]}}.

English leaves have 4 rows per message (D37, patch_arm9): the 12 rows 1-3, the 3 choices, then each message's
row 4. The engine reads 19 rows, so every leaf must be written in this layout (patch() writes all 302).

    .venv/Scripts/python -X utf8 tools/chattext.py extract   -> script/ja/chat.json
"""
import json
import sys
from pathlib import Path

import glyphs
import pak

ROOT = Path(__file__).resolve().parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'chat.json', ROOT / 'script' / 'en' / 'chat.json'
DIR = (0, 3, 14)
MSGS, JA_ROWS, ROWS, CHOICES = 4, 3, 4, 3
# A row is 256 px (12 px cells; 【name】 included). Choices over 14 bytes froze the game: the centring pad count
# (14 - len) / 2 went negative and the pad loop ran away (fixed in patch_arm9).
ROW_CELLS, CHOICE_CELLS = 21, 12    # choices: 144 px in the widened bar (GROW)
FW = '　'


def parse(b: bytes) -> dict:
    rows = b.decode('cp932').split('\r\n')
    assert rows[-1] == '' and len(rows) == MSGS * JA_ROWS + CHOICES + 1, len(rows)
    msgs = []
    for m in range(MSGS):
        first, *rest = rows[m * JA_ROWS:(m + 1) * JA_ROWS]
        assert first.startswith('【') and '】' in first, first
        speaker, text = first[1:].split('】', 1)
        ind = len(speaker) + 2
        assert all(r == '' or r[:ind] == FW * ind for r in rest), rest
        msg = {'speaker': speaker, 'text': '\n'.join([text] + [r[ind:] for r in rest])}
        if '' in rest:   # empty rows without the indent (13 in all; others are indent-only)
            msg['bare'] = [i + 1 for i, r in enumerate(rest) if r == '']
        msgs.append(msg)
    return {'msgs': msgs, 'choices': rows[MSGS * JA_ROWS:-1]}


def unparse(leaf: dict) -> bytes:
    rows = []
    for m in leaf['msgs']:
        ind = FW * (len(m['speaker']) + 2)
        first, *rest = m['text'].split('\n')
        bare = m.get('bare', ())
        rows += [f"【{m['speaker']}】{first}"] + ['' if i + 1 in bare else ind + r for i, r in enumerate(rest)]
    return ''.join(r + '\r\n' for r in rows + leaf['choices']).encode('cp932')


def english(leaf: dict, speakers: dict) -> bytes:
    """English leaf: speakers from the glossary, rows as given (up to 4 per message); engine layout (docstring)."""
    rows, fourth = [], []
    for m in leaf['msgs']:
        name = glyphs.encode(glyphs.normalize(speakers.get(m['speaker'], m['speaker'])))
        ind = FW.encode('cp932') * (len(name) // 2 + 2)
        first, *rest = m['text'].split('\n')
        assert len(rest) < ROWS, f"{len(rest) + 1} rows: {m['text']!r}"
        rest += [''] * (ROWS - 1 - len(rest))
        rows += [b'\x81y' + name + b'\x81z' + glyphs.encode(glyphs.normalize(first))]   # 【name】
        rows += [ind + glyphs.encode(glyphs.normalize(r)) if r else b'' for r in rest[:JA_ROWS - 1]]
        fourth.append(ind + glyphs.encode(glyphs.normalize(rest[-1])) if rest[-1] else b'')
    choices = [glyphs.encode(glyphs.normalize(c)) for c in leaf['choices']]
    assert len(choices) == CHOICES
    for r in rows + fourth:
        assert len(r) <= 2 * ROW_CELLS, f'row is {len(r)} bytes (max {2 * ROW_CELLS}, 256 px): {r!r}'
    for r in choices:
        assert len(r) <= 2 * CHOICE_CELLS, f'choice is {len(r)} bytes (max {2 * CHOICE_CELLS}): {r!r}'
    return b''.join(r + b'\r\n' for r in rows + choices + fourth)


def patch(p, en: dict = None, speakers: dict = None):
    if en is None:
        en = json.loads(EN.read_text('utf-8'))
    if speakers is None:
        import validate
        speakers = validate.speakers()
    n = len(pak.entry(p, DIR).data.entries)
    assert sorted(int(k) for k in en) == list(range(n)), 'every chat leaf needs the 19-row layout (patch_arm9)'
    for k, leaf in en.items():
        pak.write(p, DIR + (int(k),), english(leaf, speakers))
    widen_choices(p)


# Choice box (bottom screen): frame NCER (0,3,1) cell 0, bars NCER (0,3,5) cells 0-2, both placed by the menu
# script (0,3,13) (ARM code: x 84 fx32), labels 96 x 16 at x 86; touch rects in arm9 (0x021004E8). All GROW px
# wider and GROW/2 to the left; the added width repeats each cell's plain 32-px interior OBJ (no new tiles).
GROW = 64
SCRIPT = (0, 3, 13)


def _grow_cell(d: bytearray, c: int, split: int, rep: int):
    """Cell c: OBJs at x >= split move GROW px right; each OBJ at x == rep is repeated in the gap (32 px apart).
    The new OAM run goes at the end of the CEBK block (as redraw.grow)."""
    import math
    import struct
    import redraw
    base, es, oam = redraw._ncer_table(d)
    assert es == 16
    end = 0x10 + struct.unpack_from('<I', d, 0x14)[0]
    cnt, attr, off = struct.unpack_from('<HHI', d, base + c * es)
    run = []
    for k in range(cnt):
        a0, a1, a2 = struct.unpack_from('<HHH', d, oam + off + 6 * k)
        x = (a1 & 0x1FF) - (a1 & 0x100) * 2
        if x >= split:
            a1 = (a1 & ~0x1FF) | (x + GROW) & 0x1FF
        run.append((a0, a1, a2))
        if x == rep:
            run += [(a0, (a1 & ~0x1FF) | (x + 32 * j) & 0x1FF, a2) for j in range(1, GROW // 32 + 1)]
    assert len(run) > cnt, f'cell {c}: no OBJ at x {rep}'
    mx, my, nx, ny = struct.unpack_from('<hhhh', d, base + c * es + 8)
    mx += GROW
    r = math.ceil(math.hypot(max(abs(mx), abs(nx)), max(abs(my), abs(ny))) / 4) & 63
    add = b''.join(struct.pack('<HHH', *t) for t in run)
    add += bytes(-len(add) % 4)
    struct.pack_into('<HHIhhhh', d, base + c * es, len(run), (attr & ~63) | r, end - oam, mx, my, nx, ny)
    d[end:end] = add
    struct.pack_into('<I', d, 0x14, end - 0x10 + len(add))
    struct.pack_into('<I', d, 0x08, len(d))


def widen_choices(p):
    from namehack import asm
    s = bytearray(pak.read(p, SCRIPT))
    if s[0x338:0x33C] != asm('add r3, r3, #0x50', 0):
        return                                        # already widened (patch runs once per build)

    def code(o, old, new):
        assert s[o:o + 4] == asm(old, 0), f'menu script {o:#x}'
        s[o:o + 4] = asm(new, 0)
    for o in (0xD0, 0x154, 0x1CC, 0x244):            # frame + 3 bars
        code(o, 'mov r2, #0x54000', f'mov r2, #{0x54000 - (GROW // 2 << 12):#x}')
    # labels: 2 px right of the bars' shift, so CHOICE_CELLS centred text sits mid-bar (x 128) as in the original
    code(0x368, 'mov r2, #0x56000', f'mov r2, #{0x56000 - (GROW // 2 - 2 << 12):#x}')
    code(0x338, 'add r3, r3, #0x50', f'add r3, r3, #{0x50 + GROW:#x}')                   # label width 96 + GROW
    pak.write(p, SCRIPT, bytes(s))
    frame, bars = bytearray(pak.read(p, (0, 3, 1))), bytearray(pak.read(p, (0, 3, 5)))
    _grow_cell(frame, 0, 88, 56)
    for c in range(3):
        _grow_cell(bars, c, 64, 32)
    pak.write(p, (0, 3, 1), bytes(frame))
    pak.write(p, (0, 3, 5), bytes(bars))


# Chat engine (object at 0x021D5900 in the schedule screen, its 15 row slots of 64 bytes at +0xC0; parser 0x02100D0C,
# states 0x021005CC, row display 0x021010A0 -> text window +0x1C, 256x64 = 4 rows of 16 px). Row 4 of each message
# lives in p_chatx (blob, 4 x 64 bytes); the display takes row msg*4+i (chat_rowd).
ROUTINES = """
    chat_row6:
        cmp     r9, #15
        addlo   r6, r4, r9, lsl #6
        bxlo    lr
        ldr     r6, p_chatx
        sub     r6, r6, #0x480
        add     r6, r6, r9, lsl #6
        bx      lr
    chat_row1:
        cmp     r9, #15
        addlo   r1, r4, r9, lsl #6
        bxlo    lr
        ldr     r1, p_chatx
        sub     r1, r1, #0x480
        add     r1, r1, r9, lsl #6
        bx      lr
    chat_rowd:
        and     r2, r4, #3
        lsr     r3, r4, #2
        cmp     r2, #3
        ldreq   r1, p_chatx
        addeq   r1, r1, r3, lsl #6
        bxeq    lr
        add     r3, r3, r3, lsl #1
        add     r3, r3, r2
        add     r1, r1, r3, lsl #6
        bx      lr
"""
ENTRIES = ('chat_row6', 'chat_row1', 'chat_rowd')
DATA = {'p_chatx': bytes(MSGS * 64)}


def patch_arm9(data: bytearray, s: dict):
    from namehack import _code, asm, bl

    def seq(addr, old, new):
        _code(data, addr, asm(new, addr), asm(old, addr))
    # parser: 19 rows; rows 15-18 (row 4 of each message) go to p_chatx (slot address - 0xC0 in r6 / r1)
    _code(data, 0x02100E30, bl(0x02100E30, s['chat_row6']), asm('add r6, r4, r9, lsl #6', 0))
    _code(data, 0x02100E54, bl(0x02100E54, s['chat_row1']), asm('add r1, r4, r9, lsl #6', 0))
    seq(0x02100E68, 'cmp r9, #0xf', 'cmp r9, #0x13')
    # choice centring: pad (14 - len) / 2 half-width '~'; over 14 bytes the count went negative and the loop ran
    # away (the "wider choices freeze", D9). Now no pad when negative.
    seq(0x02100EBC, 'rsb r0, r0, #0xe', f'rsbs r0, r0, #{2 * CHOICE_CELLS:#x}')    # centre in the wider bar
    # choice touch rects (x 86, w 84 at chat+0x484..): GROW wider, GROW/2 left (widen_choices)
    seq(0x021004E8, 'mov r3, #0x56', f'mov r3, #{0x56 - GROW // 2:#x}')
    seq(0x021004F8, 'mov r2, #0x54', f'mov r2, #{0x54 + GROW:#x}')
    seq(0x02100EC4, 'lsrs r8, r0, #1\nbeq 0x2100ee8', 'asrs r8, r0, #1\nble 0x2100ee8')
    # 4 rows per message: opener rows 0-3, reply rows (choice + 1) * 4 + i
    seq(0x02100650, 'cmp r1, #3', 'cmp r1, #4')
    seq(0x02100AD4, 'add r1, r1, r1, lsl #1', 'lsl r1, r1, #2')
    seq(0x02100B10, 'cmp r2, #3', 'cmp r2, #4')
    seq(0x02100B24, 'add r1, r1, r1, lsl #1', 'lsl r1, r1, #2')
    _code(data, 0x021010C8, bl(0x021010C8, s['chat_rowd']), asm('add r1, r1, r4, lsl #6', 0))
    # text canvas 16 px up (y 178 -> 162 fx32) so all 4 rows show above the screen edge
    seq(0x02100D90, 'mov r0, #0xb2000', 'mov r0, #0xa2000')


def extract(p):
    n = len(pak.entry(p, DIR).data.entries)
    out = {f'{k:03}': parse(pak.read(p, DIR + (k,))) for k in range(n)}
    JA.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(len(out), 'chats ->', JA)


if __name__ == '__main__':
    if sys.argv[1:] == ['extract']:
        import build
        extract(build.load()[1])
    else:
        sys.exit(__doc__)
