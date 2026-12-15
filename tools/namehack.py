"""English player names (docs/re/name-entry.md): ARM9 patches, ITCM code, keyboard pages.

All three profile prompts (name `on`, reading `or`, nickname `oa`) run the game's 6-cell nickname screen; a
`target` word in ITCM says which 13-byte profile field it edits: surname, given name (the old reading fields)
or nickname. Each cell holds a letter pair, so a field holds 12 letters; dialogue `{pm}`/`{pn}` and the other
name displays read those fields.

Typing: the keyboard pages hold full-width letters (Ａ-Ｚ), ・ (space) and －. The game stores the key in the
next cell as usual; `norm` (run every frame from the screen's is-done check) folds it into the previous cell when
that cell holds one letter, else turns it into a one-letter cell. Letters keep the case of their key (one page
with both cases, see KEYBOARD_FILES), so every FIRST x SECOND pair is typeable. Backspace (`del_hook`) removes one letter.
The field label (Last / First / Nick) is swapped in OBJ VRAM by `label`, also every frame.
"""
import json
import struct
from pathlib import Path

from keystone import KS_ARCH_ARM, KS_MODE_ARM, Ks

import birthplace
import caption
import charnames
import chattext
import encyclopedia
import popups
import uitext

SAVE = 0x02188614
SUR, GIV = SAVE + 0x33E1, SAVE + 0x33E8          # 7-byte kanji fields (no longer shown)
SUR_R, GIV_R, NICK = SAVE + 0x33EF, SAVE + 0x33FC, SAVE + 0x3409   # 13-byte fields: the English names
# OS_GetInitArenaLo (0x02016570) literal for the main arena: the hook blob goes there (see patch_arm9)
MAIN_ARENA_LO, ARENA_LO_MAIN_LIT = 0x0218E880, 0x020165FC
# Fixed, so heap addresses (tools/debug/win.lua's battle object) don't move whenever the blob grows: heap = original + this
BLOB_RESERVE = 0xA000
NICK_CTOR, NICK_INIT, NICK_DONE, NICK_UPDATE, NICK_DTOR = 0x020EBE60, 0x020EF07C, 0x020EBEA4, 0x020EF52C, 0x020EBE84
MBS_TO_WCS = 0x0209D200        # (dst u16*, src sjis*) -> converts until NUL
NAME_ENTRY, READ_ENTRY, NICK_ENTRY = 0x0206D888, 0x0206DA0C, 0x0206DAE4   # request branches of the profile manager
DEFAULTS = {'sur': 'Hiyuu', 'giv': 'Tatsuma', 'nick': 'Hi-chan'}
# Field label (001/001/069 cell 1, 32x16 OBJ): `label` copies the target's tiles here every frame, but only while
# the slot holds one of the three labels (OBJ VRAM is reallocated per screen; found in a nickname-screen dump).
LABEL_VRAM = 0x06409400
LABEL_TILES = {}               # 'sur'|'giv'|'nick' -> 256 bytes, set by patch_pak (redraw.label_tiles)
# The 7-byte kanji fields (status, save header, ...: copied through 7-byte buffers) hold one marker code each;
# `conv_hook` on the SJIS -> UTF-16 converter swaps a marker for the 13-byte English field. Screens that centre a
# name with leading U+3000 counted the marker as one cell: for a k-cell name the hook drops (k-1)//2 of them when
# only spaces precede it, and swallows up to k-1 of the U+3000 after it (keeping one), so later columns stay put.
# Saves store these codes, so they are fixed (the codes builds up to fde33e0 picked) and kept out of the pair pool
# (build.patch adds them to glyphs.RESERVED).
MARKERS = {'sur': '噐', 'giv': '營'}
CBUF = 160                     # expanded-string buffer (bytes) for conv_hook
CONVERT = 0x0201A848          # (dst u16*, dst len*, src sjis*, src len*, ...); every caller passes src len* = 0
KANJI_DEFAULTS = {0x02170D70: '緋勇', 0x02170D78: '龍麻'}   # 8-byte slots copied into SUR / GIV at New Game

BLANK = ' '               # empty second half of a one-letter cell (own code, drawn like a space)
UPPER = [chr(c) for c in range(65, 91)]
LOWER = [chr(c) for c in range(97, 123)]
FIRST = UPPER + LOWER + [' ', '-', "'"]                     # 55: index = first letter of a cell
SECOND = LOWER + [' ', '-', "'", BLANK] + UPPER              # 56: index 29 = BLANK, 30.. = capitals
KEYS = {0x30FB: ' ', 0xFF0D: '-'}            # ・ (space) －; Ａ-Ｚ and ａ-ｚ are letters (every font has these)

_ks = Ks(KS_ARCH_ARM, KS_MODE_ARM)


def asm(code: str, addr: int) -> bytes:
    enc, _ = _ks.asm(code, addr)
    return bytes(enc)


def bl(src: int, dst: int) -> bytes:
    return asm(f'bl {dst:#x}', src)


def _latin():
    import glyphs
    assert glyphs.PAD == BLANK
    glyphs.LATIN.setdefault(BLANK, glyphs.LATIN[' '])


def encode_name(text: str) -> bytes:
    """Name -> Shift-JIS pair codes + NUL; an odd last letter gets the BLANK half, as typed names do."""
    import glyphs
    _latin()
    t = text + BLANK * (len(text) % 2)
    return b''.join(glyphs.pair_code(t[i:i + 2]).encode('cp932') for i in range(0, len(t), 2)) + b'\0'


SCRATCH = 64                   # blank glyphs per text font that the find hook draws letter pairs into
SCRATCH_CODES = []


NAME_PAIRS = Path(__file__).resolve().parent.parent / 'font' / 'name_pairs.json'


def pin_pairs():
    """Typed names sit in saves as pair codes, so every typeable pair keeps the code it had when saves were first
    made (font/name_pairs.json, from build d87c29b). Call before any text is encoded: new text pairs then take
    other codes instead of shifting these (29677ea's new skill names turned a saved 'Hiyuu' into 'Hih:u')."""
    import glyphs
    pinned = {k: chr(int(v, 16)) for k, v in json.loads(NAME_PAIRS.read_text('utf-8')).items()}
    spare = {ord(c) for c in glyphs.SPARE}                          # font kanji no text uses: pair codes too
    assert not {ord(c) for c in pinned.values()} & (glyphs.RESERVED - spare), 'a pinned name pair is now a real glyph'
    missing = {a + b for a in FIRST for b in SECOND} - set(pinned) - {'  '}   # '  ': birthplace pins it
    assert not missing, f'typeable name pairs not pinned in {NAME_PAIRS.name}: {sorted(missing)[:5]}'
    glyphs.PAIRS.update(pinned)
    birthplace.pin()


def reserve_pairs() -> list:
    """Assign a pair code to every pair a typed name can contain, plus SCRATCH codes (returned: font.patch_all
    gives them blank glyphs in every text font). No letter pair gets a font glyph: fonts live in RAM and ~800
    more glyphs per font crashed the game, so `find_hook` draws every pair into a scratch glyph at run time."""
    import glyphs
    _latin()
    for a in FIRST:
        for b in SECOND:
            glyphs.pair_code(a + b)
    for v in DEFAULTS.values():
        encode_name(v)
    for pr in birthplace.pairs():                # space-padded grid cells: codes before the scratch ones
        glyphs.pair_code(pr)
    used = set(glyphs.PAIRS.values()) | glyphs.TAKEN
    SCRATCH_CODES[:] = [c for c in glyphs.POOL if ord(c) not in glyphs.RESERVED and c not in used][:SCRATCH]
    assert len(SCRATCH_CODES) == SCRATCH, 'pair code pool exhausted'
    return SCRATCH_CODES


def advance(ch: str) -> int:
    """Pixels a letter takes in a pair (latin.txt; narrow letters < 6, the BLANK half 0)."""
    import glyphs
    return 0 if ch == BLANK else glyphs.LATIN[ch].advance


def letter_rows(ch: str) -> bytes:
    """12 row masks of a Latin letter (bit x = column x, columns 0-5), moved left so its ink and the shadow
    column after it fit in its advance."""
    import glyphs
    rows = glyphs.LATIN[ch].rows
    assert all('#' not in r[6:] for r in rows), f'{ch!r} is wider than 6 px'
    ink = [x for r in rows for x, c in enumerate(r) if c == '#']
    trim = max(0, max(ink) + 2 - advance(ch)) if ink and advance(ch) < 6 else 0
    assert not ink or min(ink) >= trim, f'{ch!r} does not fit its advance'
    return bytes(sum(1 << x for x, c in enumerate(r[:6]) if c == '#') >> trim for r in rows)


def letters() -> list:
    import glyphs
    _latin()
    return sorted(glyphs.LATIN)


def pair_tables() -> bytes:
    """Sorted u16 codes of every letter pair, then u16 (first letter << 8 | second letter) for each, as indexes
    into letters(). Built last: every pair code must be assigned by then."""
    import glyphs
    ix = {c: i for i, c in enumerate(letters())}
    items = sorted((ord(code), ix[pair[0]] << 8 | ix[pair[1]]) for pair, code in glyphs.PAIRS.items())
    return b''.join(struct.pack('<H', c) for c, _ in items) + b''.join(struct.pack('<H', i) for _, i in items)


def pair_table() -> bytes:
    """u16[55][56]: UTF-16 code of pair (FIRST[i], SECOND[j])."""
    import glyphs
    out = bytearray()
    for a in FIRST:
        for b in SECOND:
            out += struct.pack('<H', ord(glyphs.PAIRS[a + b]))
    return bytes(out)


ROUTINES = """
    keychar:
        ldr     r1, k_ff41
        sub     r2, r0, r1
        cmp     r2, #26
        addlo   r0, r2, #0x61
        bxlo    lr
        ldr     r1, k_ff21
        sub     r2, r0, r1
        cmp     r2, #26
        addlo   r0, r2, #0x41
        bxlo    lr
        ldr     r1, k_ff3f
        cmp     r0, r1
        moveq   r0, #0x20
        bxeq    lr
        ldr     r1, k_ff0d
        cmp     r0, r1
        moveq   r0, #0x2d
        bxeq    lr
        ldr     r1, k_2019
        cmp     r0, r1
        moveq   r0, #0x27
        bxeq    lr
        mov     r0, #0
        bx      lr
    decode:
        cmp     r0, #0
        mvneq   r0, #0
        bxeq    lr
        ldr     r2, p_tab
        mov     r3, #0
    dec_loop:
        ldr     r12, k_ntab
        cmp     r3, r12
        mvnhs   r0, #0
        bxhs    lr
        lsl     r12, r3, #1
        ldrh    r12, [r2, r12]
        cmp     r12, r0
        addne   r3, r3, #1
        bne     dec_loop
        mov     r0, #0
    dec_div:
        cmp     r3, #56
        subhs   r3, r3, #56
        addhs   r0, r0, #1
        bhs     dec_div
        mov     r1, r3
        bx      lr
    first_idx:
        cmp     r0, #0x20
        moveq   r0, #52
        bxeq    lr
        cmp     r0, #0x2d
        moveq   r0, #53
        bxeq    lr
        cmp     r0, #0x27
        moveq   r0, #54
        bxeq    lr
        cmp     r0, #0x61
        subhs   r0, r0, #0x47
        sublo   r0, r0, #0x41
        bx      lr
    second_idx:
        cmp     r0, #0x20
        moveq   r0, #26
        bxeq    lr
        cmp     r0, #0x2d
        moveq   r0, #27
        bxeq    lr
        cmp     r0, #0x27
        moveq   r0, #28
        bxeq    lr
        cmp     r0, #0x61
        subhs   r0, r0, #0x61
        sublo   r0, r0, #0x23
        bx      lr
    norm:
        push    {r4-r11, lr}
        add     r4, r0, #0xb4
        add     r5, r0, #0xac
        mov     r10, r0
        mov     r11, #0
        mov     r6, #0
    n_loop:
        cmp     r6, #6
        bge     n_done
        lsl     r0, r6, #1
        ldrh    r0, [r4, r0]
        ldr     r1, k_3000
        cmp     r0, #0
        cmpne   r0, r1
        bne     n_key
        cmp     r6, #5
        bge     n_next
        add     r1, r6, #1
        lsl     r1, r1, #1
        ldrh    r1, [r4, r1]
        ldr     r2, k_3000
        cmp     r1, #0
        cmpne   r1, r2
        beq     n_next
        mov     r11, #1
        b       n_drop
    n_key:
        bl      keychar
        movs    r7, r0
        beq     n_next
        mov     r11, #1
        mov     r8, #0
        cmp     r6, #0
        beq     n_new
        sub     r0, r6, #1
        lsl     r0, r0, #1
        ldrh    r0, [r4, r0]
        bl      decode
        cmp     r0, #0
        blt     n_new
        mov     r9, r0
        cmp     r1, #29
        bne     n_prevfull
        ldr     r2, p_firstch
        ldrb    r1, [r2, r9]
        mov     r0, r7
        bl      second_idx
        mov     r2, #56
        mla     r1, r9, r2, r0
        ldr     r2, p_tab
        lsl     r1, r1, #1
        ldrh    r1, [r2, r1]
        cmp     r1, #0
        beq     n_drop
        sub     r0, r6, #1
        lsl     r0, r0, #1
        strh    r1, [r4, r0]
        b       n_drop
    n_prevfull:
        ldr     r2, p_secondch
        ldrb    r8, [r2, r1]
    n_new:
        mov     r0, r7
        mov     r1, r8
        bl      first_idx
        mov     r2, #56
        mul     r1, r0, r2
        add     r1, r1, #29
        ldr     r2, p_tab
        lsl     r1, r1, #1
        ldrh    r1, [r2, r1]
        cmp     r1, #0
        beq     n_drop
        lsl     r0, r6, #1
        strh    r1, [r4, r0]
    n_next:
        add     r6, r6, #1
        b       n_loop
    n_drop:
        mov     r0, r6
    n_shift:
        cmp     r0, #5
        bge     n_shift_end
        add     r1, r0, #1
        lsl     r1, r1, #1
        ldrh    r2, [r4, r1]
        lsl     r3, r0, #1
        strh    r2, [r4, r3]
        add     r0, r0, #1
        b       n_shift
    n_shift_end:
        mov     r2, #0
        strh    r2, [r4, #10]
        ldrb    r0, [r5]
        cmp     r0, r6
        subhi   r0, r0, #1
        strb    r0, [r5]
        b       n_loop
    n_done:
        cmp     r11, #0
        ldrbne  r0, [r10]
        orrne   r0, r0, #0x1a
        strbne  r0, [r10]
        pop     {r4-r11, pc}
    done_wrap:
        push    {r0, lr}
        bl      norm
        bl      label
        pop     {r0, lr}
        ldr     r12, p_done
        bx      r12
    del_hook:
        push    {r4-r6, lr}
        mov     r4, r0
        add     r5, r4, #0xb4
        ldrb    r6, [r4, #0xac]
        lsl     r0, r6, #1
        ldrh    r0, [r5, r0]
        ldr     r1, k_3000
        cmp     r0, #0
        beq     d_back
        cmp     r0, r1
        bne     d_have
    d_back:
        cmp     r6, #0
        beq     d_out
        sub     r6, r6, #1
    d_have:
        lsl     r0, r6, #1
        ldrh    r0, [r5, r0]
        bl      decode
        cmp     r0, #0
        blt     d_clear
        cmp     r1, #29
        beq     d_clear
        mov     r2, #56
        mul     r1, r0, r2
        add     r1, r1, #29
        ldr     r2, p_tab
        lsl     r1, r1, #1
        ldrh    r1, [r2, r1]
        lsl     r0, r6, #1
        strh    r1, [r5, r0]
        add     r6, r6, #1
        cmp     r6, #5
        movhi   r6, #5
        b       d_out
    d_clear:
        ldr     r1, k_3000
        lsl     r0, r6, #1
        strh    r1, [r5, r0]
    d_out:
        strb    r6, [r4, #0xac]
        pop     {r4-r6, pc}
"""

# NNS_G2dFontFindGlyphIndex (0x0201060C, font*, code) -> glyph index. For a letter-pair code, draw the pair
# into the next of SCRATCH rotating glyphs of that font (same stroke/shadow/corner rules as font.render; turned
# a quarter clockwise when CGLP flags bit 0 marks a vertical font, e.g. (0,26,24)) and return its index.
# The second letter is drawn at the first one's advance and the slot's CWDH advance is set to the sum (p_ladv:
# 6, less for narrow letters, 0 for a BLANK half): NNS DrawString steps by it. The dialogue typewriter instead
# places character `col` at col * 12 (0x0209E11C row 1, 0x0209E360 row 2): tw_x1 / tw_x2 replace that multiply
# with the sum of the advances before it (r9 = the text box).
FIND_ROUTINES = """
    find_hook:
        push    {r4-r8, lr}
        mov     r4, r0
        mov     r5, r1
        mov     r0, r1
        bl      name_lookup
        cmp     r0, #0
        blt     fh_orig
        mov     r6, r0
        ldr     r1, slot_ctr
        add     r1, r1, #1
        ldr     r2, k_smask
        and     r1, r1, r2
        str     r1, slot_ctr
        ldr     r2, p_scratch
        lsl     r1, r1, #1
        ldrh    r1, [r2, r1]
        mov     r0, r4
        bl      orig_find
        ldr     r2, k_ffff
        cmp     r0, r2
        beq     fh_orig
        mov     r7, r0
        ldr     r0, [r4]
        ldr     r0, [r0, #8]
        mov     r1, r6
        mov     r2, r7
        bl      compose
        ldr     r1, p_ladv
        ldrb    r8, [r1, r6, lsr #8]
        and     r0, r6, #0xff
        ldrb    r0, [r1, r0]
        add     r8, r8, r0
        mov     r0, r4
        mov     r1, r7
        ldr     r12, p_widths
        blx     r12
        strb    r8, [r0, #2]
        mov     r0, r7
        pop     {r4-r8, pc}
    fh_orig:
        mov     r0, r4
        mov     r1, r5
        pop     {r4-r8, lr}
    orig_find:
        push    {r3, lr}
        ldr     pc, p_find_body
    tw_x1:
        push    {r0-r3, r5, r6, r12, lr}
        add     r5, r9, #0x2e
        b       tw_x
    tw_x2:
        push    {r0-r3, r5, r6, r12, lr}
        add     r5, r9, #0x88
    tw_x:
        mov     r6, r4
        mov     r4, #0
    tw_loop:
        subs    r6, r6, #1
        blt     tw_done
        ldrh    r0, [r5], #2
        bl      name_lookup
        cmp     r0, #0
        addlt   r4, r4, #12
        blt     tw_loop
        ldr     r1, p_ladv
        ldrb    r2, [r1, r0, lsr #8]
        add     r4, r4, r2
        and     r0, r0, #0xff
        ldrb    r2, [r1, r0]
        add     r4, r4, r2
        b       tw_loop
    tw_done:
        pop     {r0-r3, r5, r6, r12, pc}
    name_lookup:
        push    {r4, lr}
        ldr     r1, p_ncodes
        mov     r2, #0
        ldr     r3, k_ncount
    nl_loop:
        cmp     r2, r3
        mvnhs   r0, #0
        pophs   {r4, pc}
        add     r12, r2, r3
        lsr     r12, r12, #1
        lsl     r4, r12, #1
        ldrh    r4, [r1, r4]
        cmp     r4, r0
        addlo   r2, r12, #1
        blo     nl_loop
        movhi   r3, r12
        bhi     nl_loop
        ldr     r2, k_ncount
        add     r1, r1, r2, lsl #1
        lsl     r12, r12, #1
        ldrh    r0, [r1, r12]
        pop     {r4, pc}
    px_of:
        push    {r4, r5, lr}
        mov     r4, r0
        ldrb    r0, [r4]
        ldrb    r1, [r4, #1]
        orr     r0, r1, r0, lsl #8
        ldr     r1, k_msur
        cmp     r0, r1
        ldreq   r4, lit_sur
        beq     px_go
        ldr     r1, k_mgiv
        cmp     r0, r1
        ldreq   r4, lit_giv
        beq     px_go
        ldr     r1, p_cmarks
    px_cm:
        ldrh    r2, [r1], #4
        cmp     r2, #0
        beq     px_go
        cmp     r2, r0
        bne     px_cm
        ldrh    r4, [r1, #-2]
        ldr     r2, p_cnames
        add     r4, r4, r2
    px_go:
        ldr     r0, p_cbuf
        mov     r1, #0
        mov     r2, #0
    px_zero:
        str     r1, [r0, r2]
        add     r2, r2, #4
        cmp     r2, #32
        blo     px_zero
        mov     r1, r4
        ldr     r12, lit_mbs
        blx     r12
        ldr     r4, p_cbuf
        mov     r5, #0
    px_loop:
        ldrh    r0, [r4], #2
        cmp     r0, #0
        beq     px_done
        bl      name_lookup
        cmp     r0, #0
        addlt   r5, r5, #12
        blt     px_loop
        ldr     r1, p_ladv
        ldrb    r2, [r1, r0, lsr #8]
        add     r5, r5, r2
        and     r0, r0, #0xff
        ldrb    r2, [r1, r0]
        add     r5, r5, r2
        b       px_loop
    px_done:
        mov     r0, r5
        pop     {r4, r5, pc}
    compose:
        push    {r4-r11, lr}
        sub     sp, sp, #96
        ldrb    r4, [r0]
        ldrb    r5, [r0, #1]
        ldrh    r6, [r0, #2]
        cmp     r4, #12
        bne     c_out
        ldrb    r4, [r0, #7]
        add     r7, r0, #8
        mla     r7, r2, r6, r7
        lsr     r8, r1, #8
        and     r9, r1, #0xff
        ldr     r11, p_ladv
        ldrb    r11, [r11, r8]
        ldr     r0, p_letters
        add     r8, r8, r8, lsl #1
        add     r8, r0, r8, lsl #2
        add     r9, r9, r9, lsl #1
        add     r9, r0, r9, lsl #2
        mov     r10, #0
    c_m:
        ldrb    r0, [r8, r10]
        ldrb    r1, [r9, r10]
        orr     r0, r0, r1, lsl r11
        str     r0, [sp, r10, lsl #2]
        add     r10, r10, #1
        cmp     r10, #12
        blo     c_m
        tst     r4, #1
        beq     c_flat
        mov     r10, #0
    c_ri:
        mov     r1, #0
        mov     r12, #0
    c_rj:
        rsb     r2, r12, #11
        ldr     r2, [sp, r2, lsl #2]
        lsr     r2, r2, r10
        and     r2, r2, #1
        orr     r1, r1, r2, lsl r12
        add     r12, r12, #1
        cmp     r12, #12
        blo     c_rj
        add     r2, sp, #48
        str     r1, [r2, r10, lsl #2]
        add     r10, r10, #1
        cmp     r10, #12
        blo     c_ri
        mov     r10, #0
    c_rc:
        add     r2, sp, #48
        ldr     r1, [r2, r10, lsl #2]
        str     r1, [sp, r10, lsl #2]
        add     r10, r10, #1
        cmp     r10, #12
        blo     c_rc
    c_flat:
        mov     r0, #0
        mov     r1, #0
    c_zero:
        cmp     r1, r6
        strblo  r0, [r7, r1]
        addlo   r1, r1, #1
        blo     c_zero
        mov     r10, #0
        mov     r11, #0
    c_row:
        cmp     r10, r5
        bhs     c_out
        mov     r0, #0
        cmp     r10, #12
        ldrlo   r0, [sp, r10, lsl #2]
    c_mask:
        orr     r1, r11, r0, lsl #1
        bic     r1, r1, r0
        lsl     r2, r11, #1
        bic     r2, r2, r0
        bic     r2, r2, r1
        mov     r3, #0
        mov     r12, #0
    c_px:
        lsl     r3, r3, #2
        mov     lr, #1
        lsl     lr, lr, r12
        tst     r0, lr
        orrne   r3, r3, #1
        bne     c_pxn
        tst     r1, lr
        orrne   r3, r3, #2
        bne     c_pxn
        tst     r2, lr
        orrne   r3, r3, #3
    c_pxn:
        add     r12, r12, #1
        cmp     r12, #12
        blo     c_px
        add     lr, r10, r10, lsl #1
        add     lr, r7, lr
        lsr     r12, r3, #16
        strb    r12, [lr]
        lsr     r12, r3, #8
        strb    r12, [lr, #1]
        strb    r3, [lr, #2]
        mov     r11, r0
        add     r10, r10, #1
        b       c_row
    c_out:
        add     sp, sp, #96
        pop     {r4-r11, pc}
"""
# SJIS -> UTF-16 converter hook (CONVERT entry). Copies a NUL-terminated SJIS source into p_cbuf when it holds
# a name marker or a 0x7f: a marker becomes the 13-byte English field, a unit-name marker (charnames, looked up
# in p_cmarks) its English string; 0x7f (only in FORMS strings; game text
# uses ASCII letters as control codes) starts a run of ASCII letters folded into letter-pair codes, taking in
# the half-filled last cell before it ("Hiyuu" + "-kun" -> Hi yu u- ku n). Registers: r4 src, r5 dst, r6 changed, r7 room, r8 in a letter run,
# r9 original src, r10 pending FIRST index (-1 none), r11 last 2-byte code written (0 none).
# A surname marker with the given-name marker later in the string writes the given name first and the surname at
# the second marker (`swapped`): given name first, as in dialogue (D3, D13).
CONV_ROUTINES = """
    conv_hook:
        cmp     r3, #0
        bne     ch_orig
        cmp     r2, #0
        beq     ch_orig
        push    {r0, r1, r3-r11, lr}
        mov     r9, r2
        ldr     r5, p_cbuf
        cmp     r2, r5
        beq     ch_keep
        mov     r4, r2
        mov     r6, #0
        ldr     r7, k_cmax
        mov     r8, #0
        mvn     r10, #0
        mov     r11, #0
        mov     r0, #0
        str     r0, swapped
    ch_loop:
        ldrb    r0, [r4], #1
        cmp     r0, #0
        beq     ch_end
        cmp     r0, #0x7f
        beq     ch_start
        cmp     r8, #0
        beq     ch_byte
        sub     r1, r0, #0x41
        cmp     r1, #26
        blo     ch_up
        sub     r1, r0, #0x61
        cmp     r1, #26
        blo     ch_low
        cmp     r0, #0x20
        moveq   r2, #52
        moveq   r3, #26
        beq     ch_let
        cmp     r0, #0x2d
        moveq   r2, #53
        moveq   r3, #27
        beq     ch_let
        cmp     r0, #0x27
        moveq   r2, #54
        moveq   r3, #28
        beq     ch_let
        b       ch_byte
    ch_up:
        mov     r2, r1
        add     r3, r1, #30
        b       ch_let
    ch_low:
        add     r2, r1, #26
        mov     r3, r1
        b       ch_let
    ch_start:
        mov     r8, #1
        mov     r6, #1
        cmp     r11, #0
        beq     ch_loop
        ldrb    r0, [r11]
        ldrb    r1, [r11, #1]
        orr     r0, r1, r0, lsl #8
        bl      ch_findblank
        cmp     r0, #0
        blt     ch_loop
        mov     r10, r0
        mov     r5, r11
        add     r7, r7, #2
        mov     r11, #0
        b       ch_loop
    ch_let:
        cmp     r10, #0
        movlt   r10, r2
        blt     ch_loop
        mov     r0, #56
        mul     r1, r10, r0
        add     r1, r1, r3
        bl      ch_sjget
        cmp     r0, #0
        beq     ch_bad
        bl      ch_emit2
        mvn     r10, #0
        b       ch_loop
    ch_bad:
        bl      ch_flush
        mov     r10, r2
        b       ch_loop
    ch_byte:
        push    {r0}
        bl      ch_flush
        pop     {r0}
        mov     r8, #0
        sub     r1, r0, #0x81
        cmp     r1, #0x1f
        blo     ch_two
        sub     r1, r0, #0xe0
        cmp     r1, #0x1d
        blo     ch_two
        cmp     r7, #0
        beq     ch_end
        strb    r0, [r5], #1
        sub     r7, r7, #1
        mov     r11, #0
        b       ch_loop
    ch_two:
        ldrb    r1, [r4], #1
        cmp     r1, #0
        beq     ch_end
        orr     r0, r1, r0, lsl #8
        ldr     r3, k_msur
        cmp     r0, r3
        beq     ch_sur
        ldr     r3, k_mgiv
        cmp     r0, r3
        beq     ch_giv
        ldr     r1, p_cmarks
    ch_cm:
        ldrh    r2, [r1], #4
        cmp     r2, #0
        beq     ch_cmno
        cmp     r2, r0
        bne     ch_cm
        ldrh    r12, [r1, #-2]
        ldr     r2, p_cnames
        add     r12, r12, r2
        b       ch_name
    ch_cmno:
        bl      ch_emit2
        b       ch_loop
    ch_sur:
        ldr     r12, lit_sur
        ldr     r3, k_mgiv
        mov     r1, r4
    cs_scan:
        ldrb    r2, [r1], #1
        cmp     r2, #0
        beq     ch_name
        sub     r0, r2, #0x81
        cmp     r0, #0x1f
        subhs   r0, r2, #0xe0
        cmphs   r0, #0x1d
        bhs     cs_scan
        ldrb    r0, [r1], #1
        cmp     r0, #0
        beq     ch_name
        orr     r0, r0, r2, lsl #8
        cmp     r0, r3
        bne     cs_scan
        ldr     r12, lit_giv
        mov     r0, #1
        str     r0, swapped
        b       ch_name
    ch_giv:
        ldr     r12, lit_giv
        ldr     r0, swapped
        cmp     r0, #0
        ldrne   r12, lit_sur
        mov     r0, #0
        str     r0, swapped
        b       ch_name
    ch_name:
        mov     r6, #1
        mov     r0, r12
        mov     r3, #0
    cn_len:
        ldrb    r1, [r0], #2
        cmp     r1, #0
        addne   r3, r3, #1
        bne     cn_len
        subs    r3, r3, #1
        movmi   r3, #0
        lsr     r2, r3, #1
        ldr     r0, p_cbuf
    cn_all:
        cmp     r0, r5
        bhs     cn_drop
        ldrb    r1, [r0], #1
        cmp     r1, #0x81
        ldrbeq  r1, [r0], #1
        cmpeq   r1, #0x40
        movne   r2, #0
        bne     cn_drop
        b       cn_all
    cn_drop:
        cmp     r2, #0
        ble     ch_nl
        ldr     r1, p_cbuf
        add     r1, r1, #2
        cmp     r5, r1
        blo     ch_nl
        ldrb    r0, [r5, #-2]
        cmp     r0, #0x81
        bne     ch_nl
        ldrb    r0, [r5, #-1]
        cmp     r0, #0x40
        bne     ch_nl
        sub     r5, r5, #2
        add     r7, r7, #2
        sub     r2, r2, #1
        b       cn_drop
    ch_nl:
        ldrb    r0, [r12], #1
        cmp     r0, #0
        beq     cn_tail
        ldrb    r1, [r12], #1
        cmp     r1, #0
        beq     cn_tail
        orr     r0, r1, r0, lsl #8
        bl      ch_emit2
        b       ch_nl
    cn_tail:
        mov     r0, r4
        mov     r1, #0
    ct_cnt:
        ldrb    r12, [r0]
        cmp     r12, #0x81
        ldrbeq  r12, [r0, #1]
        cmpeq   r12, #0x40
        bne     ct_go
        add     r0, r0, #2
        add     r1, r1, #1
        b       ct_cnt
    ct_go:
        subs    r1, r1, #1
        ble     ch_loop
        cmp     r1, r3
        movgt   r1, r3
        add     r4, r4, r1, lsl #1
        b       ch_loop
    ch_end:
        bl      ch_flush
        mov     r0, #0
        strb    r0, [r5]
        cmp     r6, #0
        ldrne   r9, p_cbuf
    ch_keep:
        mov     r2, r9
        pop     {r0, r1, r3-r11, lr}
    ch_orig:
        push    {r4-r11, lr}
        ldr     pc, p_conv_body
    ch_emit2:
        cmp     r7, #2
        bxlo    lr
        lsr     r1, r0, #8
        strb    r1, [r5], #1
        strb    r0, [r5], #1
        sub     r11, r5, #2
        sub     r7, r7, #2
        bx      lr
    ch_flush:
        cmp     r10, #0
        bxlt    lr
        push    {lr}
        mov     r1, #56
        mul     r0, r10, r1
        add     r1, r0, #29
        bl      ch_sjget
        mvn     r10, #0
        pop     {lr}
        b       ch_emit2
    ch_sjget:
        ldr     r0, p_sjis
        add     r0, r0, r1, lsl #1
        ldrb    r1, [r0]
        ldrb    r0, [r0, #1]
        orr     r0, r0, r1, lsl #8
        bx      lr
    ch_findblank:
        ldr     r1, p_sjis
        add     r1, r1, #58
        mov     r2, #0
    fb_loop:
        ldrb    r3, [r1]
        ldrb    r12, [r1, #1]
        orr     r3, r12, r3, lsl #8
        cmp     r3, r0
        moveq   r0, r2
        bxeq    lr
        add     r1, r1, #112
        add     r2, r2, #1
        cmp     r2, #55
        blo     fb_loop
        mvn     r0, #0
        bx      lr
"""
# Honorific forms (sprintf formats of the address-form builder 0x0207A0EC; %s = a name field). ASCII letters:
# conv_hook folds them into pairs at draw time.
FORMS = {'%sくん': '%s-kun', '%sクン': '%s-kun', '%s君': '%s-kun', '%sく～ん': '%s-kuuun', '%sさん': '%s-san',
         '%sサン': '%s-san', '%s様': '%s-sama', '%s先輩': '%s-senpai', '%sッち': '%s-cchi',
         'センパイ': 'Senpai', 'ダーリン': 'Darling', 'アミーゴ': 'Amigo', 'お兄チャン': 'Onii-chan',
         '師匠': 'Master', 'アニキ': 'Aniki', '先生': 'Sensei', 'ご主人様': 'Master'}
FORM_POOL = (0x0207A0EC, 0x0207AD64)   # builder code + literal pools
FORM_STRINGS = (0x02171A34, 0x02171C70)
# party screen card names (0x020CE464): 3-cell name slots, 5 U+3000 apart (column 8); one more puts the second
# name at column 9, off screen for the right card (popups.py moves the cards' name texts)
CARD_FMT_PTR, CARD_FMT_JA = 0x020CE628, 0x02173C18
CARD_FMT = '\n\n\n\n'.join(['%s' + '　' * 6 + '%s'] * 3)


def sjis_pairs() -> bytes:
    """[55][56] SJIS pair codes, big-endian (lead byte first)."""
    import glyphs
    return b''.join(glyphs.PAIRS[a + b].encode('cp932') for a in FIRST for b in SECOND)


def forms_blob() -> tuple[bytes, dict]:
    """(NUL-terminated ASCII forms, {english: offset})."""
    blob, off = b'', {}
    for en in dict.fromkeys(FORMS.values()):
        off[en] = len(blob)
        text = en.replace('%s', '%s\x7f') if '%s' in en else '\x7f' + en     # 0x7f starts conv_hook folding
        blob += text.encode('ascii') + b'\0'
    return blob, off


FIND_GLYPH = 0x0201060C
GLYPH_WIDTHS = 0x02010654     # NNS_G2dFontGetCharWidthsFromIndex (font*, index) -> CWDH entry (left, width, advance)
# Battle map status panel (0x02117D78): sprintf(buf, "%s%s", surname, given), the full name as in the Japanese.
# `panel_name` prints "given surname" when it fits PANEL_PX (px_of sums the letter advances), else the given name
# alone; the surname alone when the given name is empty or the single space unit records use for "none".
PANEL_NAME, SPRINTF = 0x02117D78, 0x02019F78
PANEL_PX = 86                 # Japanese name area: level digit to the panel's right edge
# Oboro Kitan character gallery (0x0214105C): the same sprintf, 3 name columns at x 12/92/172 (label +0x150, 20.12,
# set before its SET_TEXT call GALLERY_TEXT). "Tatsuma Hiyuu" and "Hisui Kisaragi" draw ~78 px, 3 px from the next
# column, closer than their own word space: `gallery_text` moves columns 1 and 2 to x 4/88 (column 3 ends <= 248).
GALLERY_NAME, GALLERY_PX, GALLERY_TEXT = 0x0214105C, 76, 0x02141068
GALLERY_X = ((12, 4), (92, 88))
# Save list (0x0211A2F0): two 64 px labels, surname at x 4, given name at x 40 (x: 20.12 fixed at label +0xCC,
# copied at +0x128 / +0x150). `slot_first` gives the first label the given name, `slot_second` the second label the
# surname and moves it to 4 px after the given name (6 put "Tatsuma Hiyuu" on the save card's last pixel column). Both use the markers, which expand to the loaded profile's
# name as the slot fields did.
SET_TEXT, SLOT_SUR, SLOT_GIV = 0x0210A160, 0x0211A2FC, 0x0211A318
# Party panels (save/prep bottom screen, 0x020CE464): sprintf (0x02003954, fmt 0x02173C18) of 6 names, each padded
# to 3 cells (36 px) with 　 in a 7-byte buffer, 2 per line 5 cells apart (conv_hook swallows the pads after a
# marker). A player surname wider than PARTY_PX ran over Lv: `party_pad` swaps it for its first pair codes (at most
# 3 cells, PARTY_CUT px) padded to 3 cells in p_pbuf. Shorter names keep the marker: raw pair codes there moved the
# gray save panel's name a cell right (raw codes draw as 12 px cells): a cut name starts at x 60, Lv at 89 -> PARTY_CUT
# 26 (scenes save_menu/prep _stress). The green prep cards (this->vtable PREP_VTABLE; one text drawn twice, the
# second name 9 cells on, popups.py) need the name to fill exactly 3 cells: the marker (drawn 27 px, pads swallowed)
# put "Hiyuu" 9 px left under the sprite and the first name into the right card's view. There every surname is cut
# (PREP_CUT px, 3 cells). party_pad tail-calls sprintf, so its lr shows 0x020CE5A8.
PARTY_CALL, PARTY_SPRINTF, PARTY_PX, PARTY_CUT, PREP_CUT = 0x020CE5A4, 0x02003954, 36, 26, 36
PREP_VTABLE = 0x02173AF4   # gray save/load/schedule panel: 0x021739E8 (both this 0x021D4554, tools/debug/regs.lua REGS_HI)
TYPEWRITER_X = {0x0209E11C: 'tw_x1', 0x0209E360: 'tw_x2'}   # smulbb r4, r4, r2 (r2 = 12): x of the next character


def itcm_block(base: int) -> tuple[bytes, dict]:
    """ITCM code + data at `base`; returns (bytes, symbol addresses)."""
    defaults = {k: encode_name(v) for k, v in DEFAULTS.items()}
    for k, v in defaults.items():
        assert len(v) <= 13, (k, v)
    ntab = pair_tables()
    data = {                                    # label -> bytes, placed after the code
        'p_tab': pair_table(),
        'p_firstch': bytes(ord(c) for c in FIRST),
        'p_secondch': bytes(0 if c == BLANK else ord(c) for c in SECOND),
        'p_ncodes': ntab,
        'p_panelfmt': b'%s\x7f %s\0',
        'p_letters': b''.join(letter_rows(c) for c in letters()),
        'p_ladv': bytes(advance(c) for c in letters()),
        'p_scratch': b''.join(struct.pack('<H', ord(c)) for c in SCRATCH_CODES),
        'p_labels': b''.join(LABEL_TILES[k] for k in ('sur', 'giv', 'nick')),
        'p_cbuf': bytes(CBUF),
        'p_sjis': sjis_pairs(),
        'p_forms': forms_blob()[0],
        'p_cmarks': charnames.itcm_data()[0],
        'p_cnames': charnames.itcm_data()[1],
        'p_cardfmt': CARD_FMT.encode('cp932') + b'\0',
        'p_empty': bytes(4),
        'p_slotgiv': MARKERS['giv'].encode('cp932') + b'\0',
        'p_slotsur': MARKERS['sur'].encode('cp932') + b'\0',
        'p_pbuf': bytes(6 * 16),
        **chattext.DATA,
    }
    msur, mgiv = (int.from_bytes(MARKERS[k].encode('cp932'), 'big') for k in ('sur', 'giv'))
    # keystone: no `ldr rX, =imm` pools and no `@` comments, so literals are labelled words. Data whose
    # address the code needs sits after the code at offsets computed in a first pass.
    entries = ('enter_sur', 'enter_giv', 'enter_nick', 'get_target', 'prefill', 'done_wrap', 'del_hook',
               'find_hook', 'conv_hook', 'tw_x1', 'tw_x2', 'panel_name', 'gallery_name', 'slot_first', 'slot_second',
               'party_pad', 'gallery_text') + chattext.ENTRIES

    def source(addr):
        lits = '\n'.join(f'    {k}: .word {addr.get(k, 0):#x}' for k in data)
        return '\n'.join(f'b {e}' for e in entries) + f"""
    enter_sur:
        ldr     r12, lit_sur
        str     r12, target
        ldr     r0, [sp, #8]
        bx      lr
    enter_nick:
        ldr     r12, lit_nick
        str     r12, target
        ldr     r0, [sp, #8]
        bx      lr
    enter_giv:
        ldr     r12, lit_giv
        str     r12, target
        ldr     r0, [sp, #8]
        ldr     r12, lit_namebody
        bx      r12
    get_target:
        ldr     r0, target
        bx      lr
    prefill:
        push    {{r4, lr}}
        mov     r4, r0
        mov     r1, #3
        strb    r1, [r4, #0x8c]
        add     r0, r4, #0xb4
        ldr     r1, target
        ldr     r12, lit_mbs
        blx     r12
        mov     r0, #0
    pf_count:
        cmp     r0, #5
        bhs     pf_done
        add     r1, r4, r0, lsl #1
        ldrh    r1, [r1, #0xb4]
        cmp     r1, #0
        addne   r0, r0, #1
        bne     pf_count
    pf_done:
        strb    r0, [r4, #0xac]
        pop     {{r4, pc}}
    label:
        push    {{r4-r6, lr}}
        ldr     r4, k_label_vram
        ldr     r5, p_labels
        mov     r6, #0
    lb_find:
        cmp     r6, #3
        popeq   {{r4-r6, pc}}
        add     r0, r5, r6, lsl #8
        mov     r1, #0
    lb_cmp:
        ldr     r2, [r0, r1]
        ldr     r3, [r4, r1]
        cmp     r2, r3
        addne   r6, r6, #1
        bne     lb_find
        add     r1, r1, #4
        cmp     r1, #0x100
        blo     lb_cmp
        ldr     r0, target
        ldr     r1, lit_sur
        mov     r6, #0
        cmp     r0, r1
        ldrne   r1, lit_giv
        movne   r6, #1
        cmpne   r0, r1
        movne   r6, #2
        add     r0, r5, r6, lsl #8
        mov     r1, #0
    lb_copy:
        ldr     r2, [r0, r1]
        str     r2, [r4, r1]
        add     r1, r1, #4
        cmp     r1, #0x100
        blo     lb_copy
        pop     {{r4-r6, pc}}
    {CONV_ROUTINES}
    {ROUTINES}
    {FIND_ROUTINES}
    {chattext.ROUTINES}
    gallery_name:
        ldr     r12, k_gallerypx
        b       name_fit
    panel_name:
        ldr     r12, k_panelpx
    name_fit:
        push    {{r12}}
        ldrb    r12, [r3]
        cmp     r12, #0x20
        cmpne   r12, #0
        addeq   sp, sp, #4
        ldreq   r12, lit_sprintf
        bxeq    r12
        push    {{r0-r4, lr}}
        mov     r0, r3
        bl      px_of
        mov     r4, r0
        ldr     r0, [sp, #8]
        bl      px_of
        add     r4, r4, r0
        pop     {{r0-r3}}
        mov     r12, r2
        mov     r2, r3
        ldr     r3, [sp, #8]
        cmp     r4, r3
        movls   r3, r12
        ldrls   r1, p_panelfmt
        ldrhi   r3, p_empty
        bl      {SPRINTF:#x}
        pop     {{r4, lr}}
        add     sp, sp, #4
        bx      lr
    slot_first:
        str     r0, slot_obj
        ldr     r1, p_slotgiv
        b       {SET_TEXT:#x}
    slot_second:
        push    {{r4-r6, lr}}
        mov     r4, r0
        ldr     r1, p_slotsur
        bl      {SET_TEXT:#x}
        ldr     r0, p_slotgiv
        bl      px_of
        add     r0, r0, #4
        lsl     r0, r0, #12
        ldr     r5, slot_obj
        ldr     r1, [r5, #0xcc]
        add     r1, r1, r0
        str     r1, [r4, #0xcc]
        ldr     r1, [r5, #0x128]
        add     r1, r1, r0
        str     r1, [r4, #0x128]
        ldr     r1, [r5, #0x150]
        add     r1, r1, r0
        str     r1, [r4, #0x150]
        pop     {{r4-r6, pc}}
    gallery_text:
        push    {{r4, lr}}
        mov     r4, r0
        bl      {SET_TEXT:#x}
        ldr     r0, [r4, #0x150]
        cmp     r0, #{GALLERY_X[0][0] << 12:#x}
        moveq   r0, #{GALLERY_X[0][1] << 12:#x}
        cmp     r0, #{GALLERY_X[1][0] << 12:#x}
        moveq   r0, #{GALLERY_X[1][1] << 12:#x}
        str     r0, [r4, #0x150]
        pop     {{r4, pc}}
    party_pad:
        push    {{r0-r11, lr}}
        mov     r6, #0
    pp_loop:
        cmp     r6, #2
        addlo   r7, sp, #8
        addhs   r7, sp, #44
        add     r7, r7, r6, lsl #2
        ldr     r8, p_pbuf
        add     r8, r8, r6, lsl #4
        ldr     r4, [r7]
        ldrb    r0, [r4]
        ldrb    r1, [r4, #1]
        orr     r0, r1, r0, lsl #8
        ldr     r1, k_msur
        cmp     r0, r1
        bne     pp_next
        mov     r9, #{PARTY_CUT}
        ldr     r0, [r10]
        ldr     r1, k_prepvt
        cmp     r0, r1
        moveq   r9, #{PREP_CUT}
        beq     pp_cut
        mov     r0, r4
        bl      px_of
        cmp     r0, #{PARTY_PX}
        bls     pp_next
    pp_cut:
        ldr     r4, lit_sur
        mov     r5, #0
    pp_sur:
        cmp     r5, #6
        bhs     pp_pad
        ldrb    r0, [r4, r5]
        cmp     r0, #0
        beq     pp_pad
        strb    r0, [r8, r5]
        add     r1, r5, #1
        ldrb    r0, [r4, r1]
        strb    r0, [r8, r1]
        add     r5, r5, #2
        mov     r0, #0
        strb    r0, [r8, r5]
        mov     r0, r8
        bl      px_of
        cmp     r0, r9
        bls     pp_sur
        sub     r5, r5, #2
        mov     r0, #0
        strb    r0, [r8, r5]
    pp_pad:
        cmp     r5, #6
        bhs     pp_set
        mov     r2, #0x81
        strb    r2, [r8, r5]
        add     r5, r5, #1
        mov     r2, #0x40
        strb    r2, [r8, r5]
        add     r5, r5, #1
        mov     r2, #0
        strb    r2, [r8, r5]
        b       pp_pad
    pp_set:
        str     r8, [r7]
    pp_next:
        add     r6, r6, #1
        cmp     r6, #6
        blo     pp_loop
        pop     {{r0-r11, lr}}
        b       {PARTY_SPRINTF:#x}
    target:       .word {NICK:#x}
    slot_ctr:     .word 0
    swapped:      .word 0
    slot_obj:     .word 0
    lit_sur:     .word {SUR_R:#x}
    lit_giv:      .word {GIV_R:#x}
    lit_nick:     .word {NICK:#x}
    lit_namebody: .word {NAME_ENTRY + 4:#x}
    lit_mbs:      .word {MBS_TO_WCS:#x}
    lit_sprintf:  .word {SPRINTF:#x}
    p_done:      .word {NICK_DONE:#x}
    p_find_body:  .word {FIND_GLYPH + 4:#x}
    p_widths:     .word {GLYPH_WIDTHS:#x}
{lits}
    k_ntab:       .word {len(FIRST) * len(SECOND)}
    k_ncount:     .word {len(ntab) // 4}
    k_smask:      .word {SCRATCH - 1}
    k_panelpx:    .word {PANEL_PX - 6}
    k_prepvt:     .word {PREP_VTABLE:#x}
    k_gallerypx:  .word {GALLERY_PX - 6}
    k_ffff:       .word 0xffff
    k_ff41:       .word 0xff41
    k_ff21:       .word 0xff21
    k_ff3f:       .word 0x30fb
    k_ff0d:       .word 0xff0d
    k_2019:       .word 0xffff
    k_3000:       .word 0x3000
    k_label_vram: .word {LABEL_VRAM:#x}
    k_msur:       .word {msur:#x}
    k_mgiv:       .word {mgiv:#x}
    k_cmax:       .word {CBUF - 1}
    p_conv_body:  .word {CONVERT + 4:#x}
    """

    n = len(asm(source({}), base))
    addr, at = {}, base + n
    for k, v in data.items():
        addr[k] = at
        at += len(v) + (-len(v) % 4)
    code = asm(source(addr), base)
    assert len(code) == n
    blob = bytearray(code)
    for v in data.values():
        blob += v + b'\0' * (-len(v) % 4)
    syms = {e: base + 4 * i for i, e in enumerate(entries)}
    syms['forms'] = addr['p_forms']
    syms['cardfmt'] = addr['p_cardfmt']
    for k in ('sur', 'giv', 'nick'):
        syms['def_' + k] = base + len(blob)
        blob += defaults[k] + b'\0' * (-len(defaults[k]) % 4)
    return bytes(blob), syms


ARM9 = {'buf': None, 'writes': []}      # write log of the arm9 main section: (offset, length, by)


def log_write(buf, o: int, n: int, by: str):
    """Record a write into the arm9 buffer (other buffers pass through); two writes may not overlap. patch_arm9 then
    fails on any changed byte no write covers (pipeline §Checks: write log)."""
    if buf is not ARM9['buf']:
        return
    for s, m, b in ARM9['writes']:
        assert o + n <= s or s + m <= o, f'arm9 write {o + 0x02000000:#x}+{n} ({by}) overlaps {s + 0x02000000:#x}+{m} ({b})'
    ARM9['writes'].append((o, n, by))


def _word(data: bytearray, addr: int, value: int, expect: int):
    o = addr - 0x02000000
    old = struct.unpack_from('<I', data, o)[0]
    assert old == expect, f'{addr:#x}: {old:#x} != {expect:#x}'
    log_write(data, o, 4, 'word')
    struct.pack_into('<I', data, o, value)


def _code(data: bytearray, addr: int, new: bytes, expect: bytes):
    o = addr - 0x02000000
    assert bytes(data[o:o + len(expect)]) == expect, f'{addr:#x}: unexpected code'
    log_write(data, o, len(new), 'code')
    data[o:o + len(new)] = new


def check_writes(orig: bytes, data: bytes):
    """Every changed arm9 byte lies inside a logged write. Returns the log as text lines."""
    cover = bytearray(len(data))
    for o, n, _ in ARM9['writes']:
        cover[o:o + n] = b'\1' * n
    bad = [i for i in range(len(orig)) if orig[i] != data[i] and not cover[i]]
    assert not bad, f'{len(bad)} arm9 bytes changed with no logged write, first {bad[0] + 0x02000000:#x}'
    return [f'{o + 0x02000000:08X} {n} {by}' for o, n, by in sorted(ARM9['writes'])]


def patch_arm9(rom):
    import glyphs
    a9 = rom.loadArm9()
    main = next(s for s in a9.sections if s.ramAddress == 0x02000000)
    data = bytearray(main.data)
    ARM9.update(buf=data, writes=[])
    # The blob gets its own autoload block at the start of the main arena, and the arena starts after it. It used
    # to sit in free ITCM, but the ITCM arena (0x01FF8920..) is the ending movie's work area: after the credits the
    # hooks ran overwritten code and the game crashed. do_autoload (0x02000A1C) cleans/invalidates the caches per
    # block, so code here is safe on hardware too.
    base = MAIN_ARENA_LO
    blob, s = itcm_block(base)
    assert len(blob) <= BLOB_RESERVE, f'hook blob {len(blob):#x} > reserve {BLOB_RESERVE:#x}: raise it (and win.lua)'
    _word(data, ARENA_LO_MAIN_LIT, base + BLOB_RESERVE, MAIN_ARENA_LO)
    a9.sections.append(type(main)(bytes(blob), base, 0))

    def call(addr, old_target, new_target):
        _code(data, addr, bl(addr, new_target), bl(addr, old_target))

    # profile manager: the name branch builds the nickname screen; the reading request (given name) runs the
    # name branch too (the reading branch would pass the nickname init its name banner); each branch entry
    # (`ldr r0, [sp, #8]`) sets `target`
    ldr_r0_sp8 = asm('ldr r0, [sp, #8]', 0)
    _code(data, NAME_ENTRY, bl(NAME_ENTRY, s['enter_sur']), ldr_r0_sp8)
    _code(data, READ_ENTRY, asm(f'b {s["enter_giv"]:#x}', READ_ENTRY), ldr_r0_sp8)
    _code(data, NICK_ENTRY, bl(NICK_ENTRY, s['enter_nick']), ldr_r0_sp8)
    call(0x0206D998, 0x020E347C, NICK_CTOR)
    call(0x0206D9CC, 0x020E6A20, NICK_INIT)
    call(0x0206AE70, 0x020E34C0, s['done_wrap'])     # per-frame is-done check: pack typed letters first
    call(0x0206AE84, 0x020E6EF4, NICK_UPDATE)
    call(0x0206AE9C, 0x020E34A0, NICK_DTOR)
    call(0x0206B080, NICK_DONE, s['done_wrap'])
    # keyboard mode byte obj+0x8C (0 kanji picker, 1 hiragana, 2 katakana, 3 alphanumeric, 4 the Done tab):
    # every tab shows the English page, but mode 0 opens the kanji picker, so it is never entered. The screen
    # starts in mode 3 (prefill), the kanji tab selects mode 1, and the up/down cycles skip 0.
    def seq(addr, old, new):
        _code(data, addr, asm(new, addr), asm(old, addr))
    seq(0x020EC124, 'strb r1, [r4, #0x8c]\nmov r0, #1\nstr r0, [r4, #0x88]',
        'mov r0, #1\nstrb r0, [r4, #0x8c]\nstr r0, [r4, #0x88]')
    seq(0x020EC998, 'cmp r0, #0', 'cmp r0, #1')
    seq(0x020EE4C8, 'cmp r0, #0', 'cmp r0, #1')
    seq(0x020EC9E4, 'cmp r0, #4\nstrbeq r1, [r4, #0x8c]\naddne r0, r0, #1\nstrbne r0, [r4, #0x8c]',
        'cmp r0, #4\nmoveq r0, #1\naddne r0, r0, #1\nstrb r0, [r4, #0x8c]')
    seq(0x020EE588, 'cmp r0, #3\nstrbeq r1, [r4, #0x8c]\naddne r0, r0, #1\nstrbne r0, [r4, #0x8c]',
        'cmp r0, #3\nmoveq r0, #1\naddne r0, r0, #1\nstrb r0, [r4, #0x8c]')
    # glyph lookup: name-only pairs are drawn into scratch glyphs at run time
    _code(data, FIND_GLYPH, asm(f'b {s["find_hook"]:#x}', FIND_GLYPH), asm('push {r3, lr}', 0))
    # nickname screen: confirm writes *target; pre-fill reads *target (replaces the hard-coded ひーちゃん)
    for addr in (0x020EC354, 0x020EE348):          # ldr r0, =NICK -> bl get_target
        ins = struct.unpack_from('<I', data, addr - 0x02000000)[0]
        assert ins & 0xFFFFF000 == 0xE59F0000, f'{addr:#x}: not ldr r0, [pc, #x]'
        assert struct.unpack_from('<I', data, addr + 8 + (ins & 0xFFF) - 0x02000000)[0] == NICK
        _code(data, addr, bl(addr, s['get_target']), struct.pack('<I', ins))
    nop = asm('nop', 0)
    pre = asm(f'mov r0, r7\nbl {s["prefill"]:#x}', 0x020EF144) + nop * 10
    _code(data, 0x020EF144, pre, bytes(data[0xEF144:0xEF144 + 48]))
    # backspace body (0x020EE460..0x020EE47C: clear cell, cursor--) -> one letter at a time
    old = asm('ldrb r0, [r4, #0xac]\nmov r1, #0x3000\nadd r0, r4, r0, lsl #1\nstrh r1, [r0, #0xb4]\n'
              'ldrb r0, [r4, #0xac]\ncmp r0, #0\nsubne r0, r0, #1\nstrbne r0, [r4, #0xac]', 0x020EE460)
    _code(data, 0x020EE460, asm(f'mov r0, r4\nbl {s["del_hook"]:#x}', 0x020EE460) + nop * 6, old)
    # defaults (copied into the profile at New Game by 0x0205CA30.. from the literal table 0x0205CB68)
    _word(data, 0x0205CB70, s['def_sur'], 0x02170D80)
    _word(data, 0x0205CB74, s['def_giv'], 0x02170D88)
    _word(data, 0x0205CB78, s['def_nick'], 0x02170D90)
    # name displays: kanji fields -> English fields (the address-form builder 0x0207ABE0/E8 keeps the
    # marker fields: its 13-byte forms are name + honorific)
    for addr in (0x0209B6D4, 0x0206B478, 0x020AF7A0, 0x0214D9CC):
        _word(data, addr, SUR_R, SUR)
    for addr in (0x0209B6D8, 0x0206B47C, 0x0214D9C4):
        _word(data, addr, GIV_R, GIV)
    # 0x020B2838 (status, save list...) copies the readings for furigana; English has none: point both at the
    # NUL that ends the 13-byte surname field (a name is at most 12 bytes)
    _word(data, 0x020B2A34, SUR_R + 12, SUR_R)
    _word(data, 0x020B2A38, SUR_R + 12, GIV_R)
    birthplace.patch_arm9(data)
    caption.patch_arm9(data)
    encyclopedia.patch_arm9(data)                      # needs encyclopedia.patch(p) first
    popups.patch_arm9(data)
    uitext.patch_arm9(data)
    chattext.patch_arm9(data, s)
    # kanji name fields: markers instead of 緋勇 / 龍麻; the converter expands them
    assert not (set(MARKERS.values()) | set(charnames.MARKS.values())) & set(glyphs.PAIRS.values()), \
        'a later pair took a marker code'
    assert not set(SCRATCH_CODES) & set(glyphs.PAIRS.values()), 'a later pair took a scratch code'
    _code(data, CONVERT, asm(f'b {s["conv_hook"]:#x}', CONVERT), asm('push {r4-r11, lr}', CONVERT))
    # text label buffer allocator 0x0210A124 (callers size it at strlen*2 cells or a fixed count): a 2-byte marker
    # got 4 cells, so a 4-cell name ("Tatsuma") lost its NUL and the save list printed the next word as a stray
    # kanji. Every label gets 8 more cells (an expanded name is at most 7 cells + NUL).
    seq(0x0210A130, 'mov r4, r1', 'add r4, r1, #8')
    # page-advance cursor (x 240, y 173 fx32): it covered the last cell of a full second row (kp1). Up to y 135,
    # above the right end of row 1 (rows: y 152-163, 175-185; the cursor bobs over y+4..y+16)
    seq(0x020986D8, 'mov r0, #0xad000', 'mov r0, #0x87000')
    call(PANEL_NAME, SPRINTF, s['panel_name'])
    call(GALLERY_NAME, SPRINTF, s['gallery_name'])
    call(GALLERY_TEXT, SET_TEXT, s['gallery_text'])
    # battle prep status (sprintf "%s~%s", surname, given at 0x020CFD08 and 0x0210452C): given name first; the
    # widest party name (Kyouichi Houraiji, 93 px) ends before the Lv mark. The player's markers then come
    # given-first too.
    seq(0x020CFCF4, 'addgt r2, sp, #0x23\nldrle r2, [pc, #0x3fc]\nldr r1, [pc, #0x3fc]\nadd r0, sp, #0x6e\nmov r3, r5',
        'addgt r3, sp, #0x23\nldrle r3, [pc, #0x3fc]\nldr r1, [pc, #0x3fc]\nadd r0, sp, #0x6e\nmov r2, r5')
    seq(0x02104518, 'addgt r2, sp, #0x1b\nldrle r2, [pc, #0x7cc]\nldr r1, [pc, #0x7cc]\nadd r0, sp, #0x64\nmov r3, r5',
        'addgt r3, sp, #0x1b\nldrle r3, [pc, #0x7cc]\nldr r1, [pc, #0x7cc]\nadd r0, sp, #0x64\nmov r2, r5')
    call(SLOT_SUR, SET_TEXT, s['slot_first'])
    call(SLOT_GIV, SET_TEXT, s['slot_second'])
    call(PARTY_CALL, PARTY_SPRINTF, s['party_pad'])
    for addr, sym in TYPEWRITER_X.items():
        _code(data, addr, bl(addr, s[sym]), asm('smulbb r4, r4, r2', addr))
    for (addr, old), k in zip(KANJI_DEFAULTS.items(), ('sur', 'giv')):
        _code(data, addr, MARKERS[k].encode('cp932').ljust(8, b'\0'), old.encode('cp932').ljust(8, b'\0'))
    _word(data, CARD_FMT_PTR, s['cardfmt'], CARD_FMT_JA)
    a = CARD_FMT_JA - 0x02000000
    assert data[a:data.index(b'\0', a)] == CARD_FMT.replace('　' * 6, '　' * 5).encode('cp932'), 'card format moved'
    # honorific forms -> ASCII copies in ITCM
    _, off = forms_blob()
    lo, hi = FORM_STRINGS
    n = 0
    for o in range(FORM_POOL[0] - 0x02000000, FORM_POOL[1] - 0x02000000, 4):
        ptr = struct.unpack_from('<I', data, o)[0]
        if lo <= ptr < hi:
            p = ptr - 0x02000000
            ja = bytes(data[p:data.index(b'\0', p)]).decode('cp932')
            if ja in FORMS:
                log_write(data, o, 4, 'honorific form')
                struct.pack_into('<I', data, o, s['forms'] + off[FORMS[ja]])
                n += 1
            else:
                assert ja == '%s', ja
    assert n == 46, n          # every non-%s format in 0x02171A34.. is referenced once from these pools

    ARM9['log'] = check_writes(main.data, data)
    main.data = bytes(data)
    rom.arm9 = a9.save(compress=False)
    return s


# Keyboard pages (001/008): Shift-JIS rows, '\n' after each row, NUL at the end. 17-column pages serve the
# hiragana / katakana / alphanumeric tabs, 11-column ones the kanji tab and the old reading screen.
# One page with both cases on every tab (D42); only the alphanumeric tab is labelled (redraw.TABS), the other
# tabs are blank and show the same page. The kanji tab is never entered.
_UP = ['ＡＢＣＤＥ　ＦＧＨＩＪ　ＫＬＭＮＯ', 'ＰＱＲＳＴ　ＵＶＷＸＹ　Ｚ・－　　']
_LO = ['ａｂｃｄｅ　ｆｇｈｉｊ　ｋｌｍｎｏ', 'ｐｑｒｓｔ　ｕｖｗｘｙ　ｚ・－　　']
_BL17 = '　' * 17
KEYBOARD = {
    'mixed': _UP + [_BL17] + _LO + [_BL17],
    'eleven': ['ＡＢＣＤＥ　ＦＧＨＩＪ', 'ＫＬＭＮＯ　ＰＱＲＳＴ', 'ＵＶＷＸＹ　Ｚ・－　　'] + ['　' * 11] * 3,
}
KEYBOARD_FILES = {(1, 8, 22): 'eleven', (1, 8, 23): 'mixed', (1, 8, 24): 'eleven', (1, 8, 25): 'mixed',
                  (1, 8, 26): 'mixed'}


def font_extra() -> dict:
    """Hand-made font cells: birthplace shi/chi, blank name markers (drawn only if a path skips the hook)."""
    marks = list(MARKERS.values()) + list(charnames.MARKS.values())
    return {**birthplace.font_extra(), **{c: ['.' * 12] * 12 for c in marks}}


def patch_pak(p):
    import glyphs
    import pak
    import redraw
    global LABEL_TILES
    LABEL_TILES = redraw.label_tiles(p)
    redraw.patch_pak(p)
    birthplace.patch_pak(p)
    caption.patch_pak(p)
    charnames.patch_pak(p, MARKERS)
    for path, page in KEYBOARD_FILES.items():
        rows = KEYBOARD[page]
        assert len({len(r) for r in rows}) == 1, page
        old = pak.read(p, path)
        assert old.count(b'\n') == len(rows), path
        pak.write(p, path, ''.join(r + '\n' for r in rows).encode('cp932') + b'\0')
