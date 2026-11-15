import util
import banners


def test_rle_roundtrip():
    data = bytes([0] * 300 + list(range(200)) + [7, 7] + [5] * 3 + [9] * 130 + [1] * 131)
    assert banners.unrle(banners.rle(data)) == data


if __name__ == '__main__':
    util.run(globals())
