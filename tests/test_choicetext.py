import util
import choicetext as C


def test_parse_and_replace():
    import glyphs
    glyphs.reset()
    slot = lambda b: b'\x00\x02\x00\x01' + b.ljust(C.SLOT, b'\0')
    d = b'\x0f\xbd' + slot('はい'.encode('cp932')) + slot(b'\x81')  # second: not a full character
    assert C.parse(d) == {6: 'はい'}
    out = C.replace(d, {'6': 'Yes'})
    assert len(out) == len(d) and out[6:6 + C.SLOT] == glyphs.encode('Yes').ljust(C.SLOT, b'\0')
    try:
        C.replace(d, {6: 'x' * 36})
        assert False, 'too long'
    except AssertionError as e:
        assert 'cells' in str(e)
    glyphs.reset()


def test_extract_matches_rom():
    if not util.has_rom():
        return
    import build, json
    p = build.load()[1]
    ja = json.loads(C.JA.read_text('utf-8'))
    assert sum(map(len, ja.values())) == 1275
    for sid, recs in ja.items():
        got = C.parse(build.pak.read(p, C.SCRIPTS + (int(sid[1:]),)))
        assert {str(o): t for o, t in got.items()} == recs, sid


if __name__ == '__main__':
    util.run(globals())
