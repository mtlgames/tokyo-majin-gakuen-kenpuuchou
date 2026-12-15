import util
import encyclopedia as E
import glyphs

FW = '　'


def test_parse_two_row_title_and_paragraphs():
    t = ('【マリア・' + FW * 3 + 'まりあ' + FW * 7 + '\n' + FW + 'アルカード】' + FW + 'あるかーど' + FW * 5 + '\n'
         + '新宿区' + FW * 15 + '\n' + 'あ' * 18 + '\n' + 'い' * 3 + FW * 15 + '\n')
    a = E.parse_article(t)
    assert a == {'title': 'マリア・アルカード', 'reading': 'まりああるかーど', 'body': '新宿区\n' + 'あ' * 18 + 'いいい'}
    assert E.parse_article('【弘法大師' + FW + '空海】' + FW + 'くうかい\n本文')['title'] == '弘法大師 空海'


def test_groups_lists_then_articles():
    texts = ['A\n', 'A\nB\n', '【a】', '【b】', FW, FW, 'C\n', 'C\n', '【c】']
    assert E.groups(texts) == [([0, 1], [2, 3]), ([4, 5], []), ([6, 7], [8])]


def test_encode_rows_are_full_width_and_capped():
    glyphs.reset()
    b = E.encode_article({'title': 'Test', 'reading': 'Tesuto', 'body': 'Hello there\nSecond'})
    rows = b.decode('cp932').split('\n')
    assert rows[-1] == '' and len(rows) == 4
    assert all(len(r) == E.ROW for r in rows[:-1])        # 18 cells each (pair codes are one char)
    assert rows[0].startswith('【') and rows[0][1 + 2] == '】'
    try:
        E.encode_article({'title': 'T', 'reading': '', 'body': '\n'.join(['x'] * E.MAX_ROWS)})
    except AssertionError:
        pass
    else:
        raise AssertionError('row cap not enforced')
    glyphs.reset()


def test_name_hash_and_az_layout():
    assert E.name_hash('dictionary_a.txt') == 0x72479E3A          # (1,7) Pak.hash in the Japanese ROM
    arts = {'1': ('Tengu', True), '2': ('Akai', False), '3': ('Abe', True), '4': ('Silver', True),
            '5': ('Shaman', True), '6': ('3 Sacred', True), '7': ('Zero', True)}
    assert E.layout(arts) == {(6, 2): ['1'], (0, 0): ['6', '3', '2'], (6, 1): ['4'], (6, 0): ['5'], (8, 2): ['7']}


if __name__ == '__main__':
    util.run(globals())
