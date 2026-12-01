import util
import fixedtext as F


def test_roundtrip_every_table():
    if not util.has_rom():
        return
    import build
    p = build.load()[1]
    for name, (path, *shape) in F.TABLES.items():
        d = build.pak.read(p, path)
        assert F.unparse(F.parse(d, *shape), *shape) == d, name


def test_row_padding_and_tag():
    recs = {'000': {'text': 'あ\n', 'tags': {'1': 'ara_0001'}}}
    d = F.unparse(recs, 2, 8, 2)
    assert d == 'あ　'.encode('cp932') + b' ' * 8 + b'\n' + '　　'.encode('cp932') + b'ara_0001\n'
    assert F.parse(d, 2, 8, 2) == recs


def test_english_keeps_lead_tags_and_untranslated_records():
    import glyphs
    glyphs.reset()
    ja = {'000': {'text': 'あ\n', 'tags': {'1': 'ara_0001'}}, '001': {'text': 'い\nう', 'tags': {}}}
    d = F.english({'000': {'text': '　Hi\n'}}, 3, 8, 2, ja)
    rows = d.split(b'\n')
    assert rows[0] == '　'.encode('cp932') + glyphs.encode('Hi') + '　'.encode('cp932') + b' ' * 8
    assert rows[1].endswith(b'ara_0001') and rows[2].startswith('い'.encode('cp932'))
    glyphs.reset()


def test_paragraph_wraps_and_keeps_name_raw():
    import glyphs
    glyphs.reset()
    assert F.wrap('ab %s cd ef', 14, 3) == ['ab', '%s', 'cd ef']   # %s counts as 12 letters
    d = F.english({'000': {'text': 'Hi %s'}}, 13, 8, 2, {'000': {'text': 'あ\n', 'tags': {}}})
    assert b'%s' in d.split(b'\n')[0]
    glyphs.reset()


if __name__ == '__main__':
    util.run(globals())
