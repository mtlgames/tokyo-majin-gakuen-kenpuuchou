import util
import glyphs
from glyphs import Glyph

T = {chr(c): Glyph(['.'] * 12, 5) for c in range(0x20, 0x7E)}   # every char 5px wide


def test_encode_letters_space_and_tokens():
    assert glyphs.encode('Hi {pm}!') == 'Ｈｉ＿'.encode('cp932') + b'pm' + '！'.encode('cp932')


def test_encode_specials():
    assert glyphs.encode("-'\"") == '‐’”'.encode('cp932')


def test_normalize_typography():
    assert glyphs.encode('It’s “ok”… — fine') == glyphs.encode('It\'s "ok"... -- fine')


def test_unsupported_raises():
    for bad in ['a~b', 'back\\slash', 'あ', 'snake_case']:
        try:
            glyphs.encode(bad)
            assert False, bad
        except ValueError:
            pass


def test_space_and_underscore_do_not_share_a_code():
    codes = [glyphs.game_char(c) for c in glyphs.LATIN]
    assert len(codes) == len(set(codes))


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
    expected = {chr(c) for c in range(0x20, 0x7E)} - {'\\', '_'}
    assert set(glyphs.LATIN) == expected
    assert all(len(g.rows) == 12 for g in glyphs.LATIN.values())


if __name__ == '__main__':
    util.run(globals())
