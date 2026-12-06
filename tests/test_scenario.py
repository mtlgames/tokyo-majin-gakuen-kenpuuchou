import util
import glyphs
import scenario

SAMPLE = ('/1\r\nw90\r\n'
          '[ 男生徒Ａ ]―――どうやら、r\r\n'
          '　　　　　　逃げねェで来たようだな。wc\r\n'
          'fi新宿区―――中央公園foc\r\n'
          '（ドサッ）wc\r\n'
          '[ 京一 ]lpm(タイショー)、pr02だ。wc_\r\r\n'
          '_').encode('cp932') + b'\r\n\x81\r\n'       # trailing undecodable line
SPEAKERS = {'男生徒Ａ': 'Student A', '京一': 'Kyouichi'}


def test_parse():
    ms = scenario.parse(SAMPLE, 's999')
    assert [m.kind for m in ms] == ['dialog', 'caption', 'narration', 'dialog']
    a, cap, nar, k = ms
    assert (a.id, a.speaker, a.first, a.last, a.end) == ('s999-0001', '男生徒Ａ', 2, 3, 'wc')
    assert a.text == '―――どうやら、\n逃げねェで来たようだな。'
    assert cap.text == '新宿区―――中央公園'
    assert nar.text == '（ドサッ）' and nar.speaker is None
    assert k.text == '{pm}《タイショー》、{pr02}だ。' and k.end == 'wc_' and k.eol == '\r'


def test_bare_c_and_w_end_codes():
    data = '[ 京一 ]ぐはッ！！c\r\n[ 京一 ]うおおッ！！w\r\n'.encode('cp932')
    a, b = scenario.parse(data, 's999')
    assert (a.text, a.end) == ('ぐはッ！！', 'c') and (b.text, b.end) == ('うおおッ！！', 'w')


def test_insert_noop_is_identical():
    assert scenario.insert(SAMPLE, 's999', {}, SPEAKERS) == SAMPLE


def test_insert_translation_keeps_neighbors():
    out = scenario.insert(SAMPLE, 's999', {'s999-0001': 'So you showed up.',
                                           's999-0004': '{pn}, {pr02}.'}, SPEAKERS)
    lines = out.split(b'\r\n')
    assert lines[2] == b'[ ' + glyphs.encode('Student A') + b' ]' + glyphs.encode('So you showed up.') + b'wc'
    assert lines[3] == 'fi新宿区―――中央公園foc'.encode('cp932')
    assert lines[5].endswith(b'wc_\r') and b'pn' in lines[5] and b'pr02' in lines[5]
    assert out.endswith(b'_\r\n\x81\r\n')


def test_two_rows_use_r_and_indent():
    m = scenario.parse(SAMPLE, 's999')[0]
    lines = scenario.encode(m, 'First row.\nSecond row.', SPEAKERS)
    assert len(lines) == 2 and lines[0].endswith(b'r') and lines[1].startswith('　'.encode('cp932'))
    assert lines[1].endswith(b'wc')


def test_balanced_wrap_no_lone_word():
    text = "Lately, dead patients' bodies keep vanishing from Tokyo hospitals."
    w = scenario.ROW_PX - 60
    greedy, rows = glyphs.wrap(text, w), scenario.balanced_wrap(text, w)
    assert greedy[-1] == 'hospitals.' and len(rows) == len(greedy)
    assert ' '.join(rows) == text and max(map(glyphs.width, rows)) <= w and ' ' in rows[-1]


def test_paged_wrap_breaks_pages_at_phrase_end():
    text = ("What happened to Kyouichi-kun? Before bed last night, he was there. "
            "I'm so worried that I couldn't sleep at all.")
    w = scenario.ROW_PX - 60
    old, rows = scenario.balanced_wrap(text, w), scenario.paged_wrap(text, w)
    assert (len(rows) + 1) // 2 == (len(old) + 1) // 2 and len(old) > 2
    assert ' '.join(rows) == text and max(map(glyphs.width, rows)) <= w
    for k in range(1, len(rows) - 1, 2):    # every page ends a sentence or clause
        assert rows[k][-1] in '.,?!', rows


def test_too_long_raises():
    m = scenario.parse(SAMPLE, 's999')[0]
    try:
        scenario.encode(m, 'word ' * 200, SPEAKERS)
        assert False
    except ValueError as e:
        assert 's999-0001' in str(e)


def test_rom_scripts():
    if not util.has_rom():
        print('skip'); return
    import pak
    p = pak.parse(util.main_pak())
    found = {sid: scenario.parse(data, sid) for _, sid, data in scenario.scripts(p)}
    assert len(found) == 106
    assert sum(m.kind == 'dialog' for m in found['s002']) == 1504
    for sid, ms in found.items():                         # message line ranges are ordered and disjoint
        assert all(a.last < b.first for a, b in zip(ms, ms[1:])), sid


if __name__ == '__main__':
    util.run(globals())
