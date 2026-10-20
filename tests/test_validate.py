import util
import validate

JA = [{'id': 's999-0001', 'kind': 'dialog', 'first': 2, 'last': 3, 'speaker': '京一',
       'text': '{pm}、行くぜ。', 'end': 'wc', 'eol': ''}]
SP = {'京一': 'Kyouichi'}


def test_clean():
    assert validate.check(JA, {'s999-0001': "Let's go, {pm}."}, SP) == []


def test_token_mismatch():
    probs = validate.check(JA, {'s999-0001': "Let's go."}, SP)
    assert len(probs) == 1 and probs[0].startswith('s999-0001') and 'token' in probs[0]


def test_unknown_id_speaker_and_overflow():
    assert 'unknown id' in validate.check(JA, {'s999-0099': 'x'}, SP)[0]
    assert 'speaker' in validate.check(JA, {'s999-0001': '{pm}!'}, {})[0]
    assert 'rows' in validate.check(JA, {'s999-0001': '{pm} ' + 'word ' * 200}, SP)[0]


def test_bad_char():
    assert 'unsupported' in validate.check(JA, {'s999-0001': '{pm} あ'}, SP)[0]


def test_glossary_speakers():
    sp = validate.speakers()
    assert sp['京一'] == 'Kyouichi' and sp['杏子・小蒔'] == 'Kyouko & Komaki' and 'JP' not in sp and '---' not in sp


if __name__ == '__main__':
    util.run(globals())
