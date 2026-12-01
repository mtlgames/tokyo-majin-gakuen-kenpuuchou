import util
import musictext as M


def test_noop_patch_is_identical_and_english_fits():
    if not util.has_rom():
        return
    import build
    import glyphs
    p = build.load()[1]
    paths = [M.BGM, M.NAMES, *((0, 18, n) for n in M.VOICE)]
    before = {q: build.pak.read(p, q) for q in paths}
    M.patch(p, {})
    assert all(build.pak.read(p, q) == b for q, b in before.items())
    glyphs.reset()
    M.patch(p, {'bgm': {'M01': 'Curtain Up'}, 'voice': {'001_01': 'Ugh!!'}})
    assert all(len(build.pak.read(p, q)) == len(b) for q, b in before.items())
    assert M.parse(p)['bgm']['M02'] == '幕上げ～魔人学園編'
    glyphs.reset()


if __name__ == '__main__':
    util.run(globals())
