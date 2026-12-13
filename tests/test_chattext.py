import util
import chattext as C


def test_roundtrip_every_leaf():
    if not util.has_rom():
        return
    import build
    p = build.load()[1]
    n = len(build.pak.entry(p, C.DIR).data.entries)
    assert n == 302
    for k in range(n):
        b = build.pak.read(p, C.DIR + (k,))
        assert C.unparse(C.parse(b)) == b, k


def test_bare_empty_row_vs_indent_only():
    leaf = {'msgs': [{'speaker': '京一', 'text': 'a\nb\n', 'bare': [2]}, {'speaker': '京一', 'text': 'a\n\nc'}] * 2,
            'choices': ['x', 'y', 'z']}
    b = C.unparse(leaf)
    rows = b.decode('cp932').split('\r\n')
    assert rows[2] == '' and rows[4] == '　' * 4
    assert C.parse(b) == leaf


def test_english_indent_follows_the_english_name():
    import glyphs
    glyphs.reset()
    leaf = {'msgs': [{'speaker': '京一', 'text': 'Hey\nthere\n'}] * 4, 'choices': ['A', 'B', 'C']}
    rows = C.english(leaf, {'京一': 'Kyouichi'}).split(b'\r\n')
    assert rows[0].startswith('【'.encode('cp932')) and rows[0][2 + 8:12] == '】'.encode('cp932')
    assert rows[1].startswith('　'.encode('cp932') * 6) and rows[2] == b''   # 4 name cells + brackets
    assert len(rows) == 20 and rows[-1] == b''        # 12 rows, 3 choices, 4 fourth rows (engine layout)
    glyphs.reset()


def test_fourth_row_goes_after_the_choices():
    import glyphs
    glyphs.reset()
    msgs = [{'speaker': '京一', 'text': 'a\nb\nc\nd'}] + [{'speaker': '京一', 'text': 'x\ny'}] * 3
    rows = C.english({'msgs': msgs, 'choices': ['A', 'B', 'C']}, {'京一': 'Kyouichi'}).split(b'\r\n')
    fw6 = '　'.encode('cp932') * 6
    assert rows[2] == fw6 + glyphs.encode('c') and rows[15] == fw6 + glyphs.encode('d')
    assert rows[16:19] == [b'', b'', b''] and rows[12] == glyphs.encode('A')
    glyphs.reset()


if __name__ == '__main__':
    util.run(globals())
