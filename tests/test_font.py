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


def test_pair_rows_put_letters_side_by_side():
    import glyphs
    rows = font.pair_rows('Hi')
    assert len(rows) == 12 and all(len(r) == 12 for r in rows)
    assert [r[:6] for r in rows] == glyphs.LATIN['H'].rows
    assert [r[6:] for r in rows] == glyphs.LATIN['i'].rows


def test_patch_all_adds_pairs_and_keeps_japanese():
    if not util.has_rom():
        print('skip'); return
    import glyphs, pak
    before = pak.parse(util.main_pak())
    after = pak.parse(util.main_pak())
    glyphs.reset()
    glyphs.RESERVED = font.used_codes(before)
    try:
        glyphs.encode('Hello there, Tatsuma.')
        done = font.patch_all(after)
    finally:
        glyphs.RESERVED = set()
    assert len(done) == 13 and (2, 14, 1) in done and font.CAPTION in done
    pak.build(after)                                  # compact PAK (2,14) must still fit
    sample = list(range(0x3041, 0x3100)) + [ord(c) for c in '京一醍醐美里葵学園新宿']
    for path in done:
        x, y = pak.read(before, path), pak.read(after, path)
        n = font.info(x)[2]
        assert not {ord(c) for c in glyphs.PAIRS.values()} & font.codes(x)
        for c in sample:
            if font.lookup(x, c) is not None:
                assert font.lookup(y, c) == font.lookup(x, c), (path, hex(c))
        for pair, ch in glyphs.PAIRS.items():
            g = font.lookup(y, ord(ch))
            assert g >= n and font.glyph(y, g) == font.pair_glyph(path, pair, font.info(y)[1])
    glyphs.reset()


def test_rotate_cw_puts_first_letter_on_top():
    rows = ['ab', 'cd', 'ef']
    assert font.rotate_cw(rows) == ['eca', 'fdb']
    import glyphs
    rot = font.rotate_cw(font.pair_rows('Hi'))
    assert '#' in ''.join(rot[:6]) and rot[:6] == font.rotate_cw(font.pair_rows('H.'.replace('.', ' ')))[:6]


if __name__ == '__main__':
    util.run(globals())
