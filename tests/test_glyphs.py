import util
import glyphs


def code(pair):
    return glyphs.pair_code(pair).encode('cp932')


def test_pairs_pack_and_pad_around_tokens():
    glyphs.reset()
    pad = glyphs.PAD
    assert glyphs.encode('Hi {pm}!') == code('Hi') + code(' ' + pad) + b'pm' + code('!' + pad)
    assert glyphs.encode('abc') == code('ab') + code('c' + pad)


def test_same_pair_same_code():
    glyphs.reset()
    a = glyphs.pair_code('ab')
    assert glyphs.pair_code('cd') != a and glyphs.pair_code('ab') == a
    assert list(glyphs.PAIRS) == ['ab', 'cd']


def test_reserved_codes_are_skipped():
    glyphs.reset()
    glyphs.RESERVED = {ord(glyphs.POOL[0])}
    try:
        assert glyphs.pair_code('xy') == glyphs.POOL[1]
    finally:
        glyphs.RESERVED = set()
        glyphs.reset()


def test_pool_is_two_byte_kanji():
    assert len(glyphs.POOL) > 5000
    assert glyphs.POOL[0] == chr(0xE000)                 # private-use (SJIS 0xF040) first: no font uses it
    assert len(set(glyphs.POOL)) == len(glyphs.POOL)
    assert all(len(c) == 1 and len(c.encode('cp932')) == 2 for c in glyphs.POOL)


def test_normalize_typography():
    glyphs.reset()
    assert glyphs.encode('It’s “ok”… — fine') == glyphs.encode('It\'s "ok"... -- fine')


def test_unsupported_raises():
    for bad in ['あ', 'tab\there']:
        try:
            glyphs.encode(bad)
            assert False, bad
        except ValueError:
            pass


def test_all_printable_ascii_encodable():
    glyphs.encode(''.join(chr(c) for c in range(0x20, 0x7F)))


def test_width():
    assert glyphs.width('abc') == 24
    assert glyphs.width('{pm}') == 48
    assert glyphs.width('ab{pm}c') == 12 + 48 + 12
    assert glyphs.width('{pr02}') == 48         # Daigo: the bare name
    assert glyphs.width('{pr17}') == 96         # "%s-senpai": 15 letters
    assert glyphs.width('{pr25}') == 84         # no form known: fallback


def test_wrap():
    assert glyphs.wrap('aaa bbb ccc', 48) == ['aaa bbb', 'ccc']
    assert glyphs.wrap('aa\nbb', 100) == ['aa', 'bb']


def test_wrap_word_too_wide():
    try:
        glyphs.wrap('a' * 10, 48)
        assert False
    except ValueError:
        pass


def test_latin_file_complete():
    assert set(glyphs.LATIN) == {chr(c) for c in range(0x20, 0x7F)} | {' '}   # + itemtext.LEAD
    assert all(len(g.rows) == 12 for g in glyphs.LATIN.values())


def test_spare_codes_come_after_the_pool_but_before_the_scratch_tail():
    pool, reserved, spare, keep = glyphs.POOL[:], set(glyphs.RESERVED), glyphs.SPARE[:], glyphs.KEEP_FREE
    try:
        glyphs.POOL[:] = list('abcdef')
        glyphs.RESERVED = {ord('b')}
        glyphs.SPARE[:] = list('XY')
        glyphs.KEEP_FREE = 2
        glyphs.reset()
        got = [glyphs.pair_code(f'{i:02}') for i in range(6)]
        assert got == list('acdXYe'), got     # free = a c d e f; e f kept for scratch until spare is used up
    finally:
        glyphs.POOL[:], glyphs.RESERVED, glyphs.SPARE[:], glyphs.KEEP_FREE = pool, reserved, spare, keep
        glyphs.reset()


if __name__ == '__main__':
    util.run(globals())
