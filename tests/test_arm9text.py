import json

import util
import arm9text as A


def test_json_matches_rom_and_covers_the_scan():
    """script/ja/arm9.json is exactly the scan minus HANDLED, and every string sits NUL-terminated at its address."""
    if not util.has_rom():
        return
    import build
    mem, base = A.arm9_mem(build.load()[0])
    ja = {int(k, 16): v for k, v in json.loads(A.JA.read_text('utf-8')).items()}
    assert ja == A.todo(A.scan(mem, base))
    for a, t in ja.items():
        b = t.encode('cp932')
        assert mem[a - base:a - base + len(b) + 1] == b + b'\0', hex(a)
    assert not set(ja) & A.handled()


def test_scan_rules():
    mem = b'\0' * 4 + '旧校舎'.encode('cp932') + b'\0\0' + '　ド'.encode('cp932') + b'\0' * 4 + b'abcd\0\0\0\0'
    found = A.scan(mem, A.LO - 4)
    assert found == {A.LO: '旧校舎'}   # single glyph after a blank: a table cell, not text; ASCII: not Japanese


if __name__ == '__main__':
    util.run(globals())
