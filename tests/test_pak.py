import util
import lz11
import pak
from pak import Entry, Pak


def sample():
    inner = Pak(0x10, 0x1234, b'\0\0\0', [Entry(0, 1, b'abcd')], b'')
    return Pak(0, 0x99, b'', [Entry(0, 2, inner), Entry(1, 3, lz11.compress(b'hi') + b'\0')], b'')


def test_synthetic_roundtrip():
    raw = pak.build(sample())
    assert pak.build(pak.parse(raw)) == raw
    p = pak.parse(raw)
    assert pak.read(p, (0, 0)) == b'abcd'
    assert pak.read(p, (1,)) == b'hi'


def test_write_grows_and_keeps_flag():
    p = pak.parse(pak.build(sample()))
    pak.write(p, (1,), b'hello there')
    pak.write(p, (0, 0), b'xyz')
    q = pak.parse(pak.build(p))
    assert pak.read(q, (1,)) == b'hello there' and pak.entry(q, (1,)).flag == 1
    assert pak.entry(q, (0, 0)).data == b'xyz\0'          # raw leaf padded to 4
    assert len(pak.entry(q, (1,)).data) % 4 == 0


def test_compact_overflow_falls_back_to_normal_layout():
    inner = Pak(0x10, 0, b'', [Entry(0, 1, b'x' * 0x10000), Entry(1, 2, lz11.compress(b'hi'))], b'')
    q = pak.parse(pak.build(Pak(0, 0, b'', [Entry(0, 0, inner)], b'')))
    sub = pak.entry(q, (0,)).data
    assert not sub.flags & 0x10                       # engine accepts the normal layout (boot-tested)
    assert pak.read(q, (0, 0)) == b'x' * 0x10000 and pak.read(q, (0, 1)) == b'hi'


def test_rom_roundtrip():
    if not util.has_rom():
        print('skip'); return
    raw = util.main_pak()
    p = pak.parse(raw)
    assert pak.build(p) == raw
    assert pak.read(p, (1, 10, 2)).startswith(b'/1\r\n')
    assert sum(1 for _ in pak.leaves(p)) == 61397


if __name__ == '__main__':
    util.run(globals())
