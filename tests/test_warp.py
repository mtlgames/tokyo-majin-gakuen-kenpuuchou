import util
import sys
sys.path.insert(0, str(util.ROOT / 'tools' / 'debug'))
import warp

SAMPLE = ('/1\r\nw90\r\n'
          '[ 京一 ]おい、r\r\n'
          '　　　　　待てよ。wc\r\n'
          'on\r\n'
          'ef01x+000y+000w+000h+000s3bo5\r\n'
          '[ 醍醐 ]ああ。wc_\r\r\n'
          'w60\r\n'
          '_').encode('cp932')


def test_skip_to_noops_earlier_lines_only():
    out = warp.skip_to(SAMPLE, 's999', 's999-0002').split(b'\r\n')
    src = SAMPLE.split(b'\r\n')
    assert len(out) == len(src)
    assert out[:5] == [b'/1', b'w1', b'w1', b'w1', b'w1']       # label kept; wait, dialogue, prompt gone
    assert out[5:] == src[5:]                                   # effect, target, later lines untouched


def test_prompts_always_skipped():
    out = warp.skip_to(SAMPLE, 's999', None).split(b'\r\n')
    src = SAMPLE.split(b'\r\n')
    assert out[4] == b'w1' and out[:4] == src[:4] and out[5:] == src[5:]


def test_skip_to_keeps_crcr_eol():
    out = warp.skip_to(SAMPLE + '\r\n[ 京一 ]よし。wc'.encode('cp932'), 's999', 's999-0003')
    assert out.split(b'\r\n')[6] == b'w1\r'


def test_scenes_tsv_parses():
    # a dropped tab merges columns (the edit tool eats trailing tabs); every route step must be "FRAMES KEYS"
    import scenes
    for name, (step, note, then, win, extra) in scenes.scenes().items():
        assert note and 0 <= step < 0xED, name
        assert all(len(s.split()) == 2 and s.split()[0].isdigit() for s in then.split(';') if s), name
        assert win == '' or win.isdigit(), name
        assert all(a.startswith('--') for a in extra[::2]), name   # flag/value pairs


def test_route_expand():
    t = {'a': (1, '', '5 x;6 y', '')}
    import scenes
    assert scenes.expand('@a;1 z|2 -*2', t) == '5 x;6 y;1 z;2 -;1 z;2 -'


util.run(globals())
