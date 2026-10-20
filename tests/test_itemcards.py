import json

import util
import itemcards as I


def test_wrap_and_lint():
    assert I.wrap('a b\nc') == ['a b', 'c']
    ja = {'000': {'name': '木刀', 'desc': '', 'name_px': 30}}
    assert I.problems({'000': {'name': 'Oak Bokken', 'desc': 'ok'}}, ja)        # name too wide
    assert I.problems({'000': {'name': 'Oak', 'desc': 'word ' * 200}}, ja)       # too many rows
    assert not I.problems({'000': {'name': 'Oak', 'desc': 'A bokken.'}}, ja)


def test_english_fits():
    en, ja = (json.loads(f.read_text('utf-8')) for f in (I.EN, I.JA))
    assert not I.problems(en, ja), I.problems(en, ja)[:5]


if __name__ == '__main__':
    util.run(globals())
