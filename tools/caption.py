"""Location captions (fi..foc) as a horizontal line, top left, instead of a vertical column at the right edge.

The caption is a sprite-text object: init 0x020675C0 passes 0x0209ED20 the font 'font_majin03' (PAK (1,8,17))
and a 12 x 168 px box; 0x020479D4 sizes the OBJ canvas from it (any w x h). 0x0209DBE0 draws the string at
x=12 with direction (0,1) when CGLP flags bit 0 (vertical) is set, (1,0) when clear; its Japanese glyphs are
stored turned clockwise. The state machine 0x0209D988 slides the box in from the right: centre x = 0xE6 + off
(off 36 -> 0), centre y 100. English: a 168 x 12 box (14 cells, same OBJ chars), flags cleared, glyphs turned
back upright, drawn at x=0; centre (X, Y) and the slide comes in from the left (X - off).
"""
import struct

import font

X, Y = 4 + 84, 12             # box centre: left edge 4 px, top 6 px
SLIDE = 36                    # the game's slide distance (state byte +0x19 runs 36 -> 0)


def unrotate(g: bytes) -> bytes:
    """2bpp 12x12 glyph turned a quarter counter-clockwise (the stored Japanese glyphs are turned clockwise)."""
    px = [b >> s & 3 for b in g for s in (6, 4, 2, 0)][:144]
    out = [px[x * 12 + 11 - y] for y in range(12) for x in range(12)]
    return bytes(out[i] << 6 | out[i + 1] << 4 | out[i + 2] << 2 | out[i + 3] for i in range(0, 144, 4))


def patch_pak(p):
    """Clear the caption font's vertical flag and turn its glyphs upright. Runs before font.patch_all."""
    import pak
    x = bytearray(pak.read(p, font.CAPTION))
    c, = struct.unpack_from('<I', x, 0x10 + 0x10)     # FINF -> CGLP data (block start + 8)
    c -= 8
    w, h, size, flags = x[c + 8], x[c + 9], struct.unpack_from('<H', x, c + 0xA)[0], x[c + 0xF]
    assert (w, h, size, flags) == (12, 12, 0x24, 1), 'caption font changed'
    x[c + 0xF] = 0
    n = font.info(bytes(x))[2]
    for i in range(n):
        o = c + 0x10 + i * size
        x[o:o + size] = unrotate(bytes(x[o:o + size]))
    pak.write(p, font.CAPTION, bytes(x))


def patch_arm9(data: bytearray):
    from namehack import _code, _word, asm

    def seq(addr, old, new):
        _code(data, addr, asm(new, addr), asm(old, addr))

    seq(0x020675EC, 'mov r1, #0xc', 'mov r1, #0xa8')        # box width
    seq(0x020675F4, 'mov r1, #0xa8', 'mov r1, #0xc')        # box height
    _word(data, 0x020678AC, (X - SLIDE) << 12, (0xE6 + SLIDE) << 12)   # start x (off-screen)
    seq(0x02067628, 'mov r1, #0x64000', f'mov r1, #{Y << 12:#x}')
    seq(0x0209DC90, 'mov r1, #0xc', 'mov r1, #0')           # draw x
    for addr, r in ((0x0209DA0C, 'r0'), (0x0209DB80, 'r0'), (0x0209DBC0, 'r0')):
        seq(addr, f'mov {r}, #0x64000', f'mov {r}, #{Y << 12:#x}')
    for addr, r in ((0x0209DA10, 'r1'), (0x0209DB84, 'r1'), (0x0209DBB0, 'r0')):
        seq(addr, f'add {r}, {r}, #0xe6', f'rsb {r}, {r}, #{X:#x}')
