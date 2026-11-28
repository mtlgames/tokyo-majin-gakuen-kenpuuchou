import util
import combotext as C


def test_roundtrip_and_coverage():
    """Every caption re-encodes to its exact field; no other record holds text except labels and voice names."""
    if not util.has_rom():
        return
    import build
    d = build.pak.read(build.load()[1], C.TABLE)
    recs = C.records(d)
    for k, r in enumerate(recs):
        s = C.decode(r)
        if C.op(r) == C.CAPTION:
            assert C.field(s) == r[C.TEXT_AT:], k
        elif s:
            assert C.op(r) in (1, 20) and (s.isascii() or s.startswith('方陣技')), (k, s)
    assert sum(C.op(r) == C.CAPTION for r in recs) == 441


def test_english_row_is_centred_in_21_cells():
    import glyphs
    glyphs.reset()
    f = C.english_field('Go!')                  # 2 cells: 'Go', '!' + PAD
    cells = [f[i:i + 2] for i in range(0, 42, 2)]
    assert cells[:9] == [C.FW.encode('cp932')] * 9 and cells[11:] == [C.FW.encode('cp932')] * 10
    assert f[42:] == bytes(C.FIELD - 42)
    try:
        C.english_field('x' * 43)
    except AssertionError:
        pass
    else:
        raise AssertionError('22 cells accepted')
    glyphs.reset()


if __name__ == '__main__':
    util.run(globals())
