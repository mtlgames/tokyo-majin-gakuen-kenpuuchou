import util
import lz11


def test_roundtrip():
    for data in [b'a', b'hello world' * 100, bytes(range(256)) * 3]:
        assert lz11.decompress(lz11.compress(data)) == data


def test_backref():
    # 'a','b' literals, then a 4-byte backref at distance 2 -> 'ababab'
    blob = b'\x11\x06\x00\x00' + bytes([0x20]) + b'ab' + bytes([0x30, 0x01])
    assert lz11.decompress(blob) == b'ababab'


def test_limit():
    assert lz11.decompress(lz11.compress(b'RTFN' + bytes(1000)), 4) == b'RTFN'


def test_rejects_non_lz11():
    try:
        lz11.decompress(b'\x10\x00\x00\x00')
        assert False
    except ValueError:
        pass


if __name__ == '__main__':
    util.run(globals())
