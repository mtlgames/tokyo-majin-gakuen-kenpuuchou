"""Sound of the re-encoded films (tools/movies.py) on small made-up ones; romcheck.py runs the same check on the build."""
import struct

import util
import movies

KEY, DELTA = b'\0\x80', b'\0\0'     # a picture's first bytes: the top bit of the first halfword marks a key frame


def film(bodies, books=b'BOOK'):
    head = bytearray(b'MODS'.ljust(0x30, b'\0') + struct.pack('<II', 0, 0x38))   # its own "key table" for rebuilt
    struct.pack_into('<III', head, 0x24, 0x30, 0x30, 1)
    out = bytearray(movies.rebuilt(bytes(head).ljust(0x38, b'\0'), [(25, b) for b in bodies]))
    struct.pack_into('<I', out, 8, len(bodies))
    b, k, _ = movies.tables(out)
    struct.pack_into('<I', out, 0x28, k + len(books))
    return bytes(out[:b] + books + out[k:])


OLD = film([KEY + b'pi' + b'word' + b'sound0', DELTA + b'pict' + b'sound1', KEY + b'word' + b'sound2'])
ENDS = [4, 6, 2]


def test_with_sound():
    new = movies.with_sound(OLD, ENDS, [KEY + b'P', KEY + b'PI', DELTA])   # key frames elsewhere than in the original
    assert [b for _, b in movies.chunks(new)] == [KEY + b'Pwordsound0' + b'\0\0\0', KEY + b'PI' + bytes(4) + b'sound1\0\0',
                                                  DELTA + b'sound2']
    books, keys, count = movies.tables(new)
    assert new[books:keys] == b'BOOK' and count == 2 and struct.unpack_from('<IIII', new, keys)[::2] == (0, 1)
    assert movies.sound_faults(OLD, ENDS, new, [3, 4, 2]) == []


def test_sound_faults():
    bodies = [b for _, b in movies.chunks(OLD)]
    faults = lambda b, ends=ENDS, **k: movies.sound_faults(OLD, ENDS, film(b, **k), ends)     # noqa: E731
    assert faults(bodies) == []
    assert faults(bodies[:2] + [KEY + b'word'])                                    # no sound (v1.1's last 53 s)
    assert faults([bodies[0], bodies[1].replace(b'sound1', b'sound2'), bodies[2]])   # another chunk's sound
    assert faults([bodies[0], DELTA + b'pict' + b'\0\0' + b'sound1', bodies[2]])   # padding before the sound
    assert faults([KEY + b'pi' + b'sound0', *bodies[1:]])                          # key frame without its 4 bytes
    assert faults(bodies[:2]) and faults(bodies, books=b'book')


def test_padded():
    assert [b for _, b in movies.chunks(movies.padded(OLD))] == [b + bytes(4) for _, b in movies.chunks(OLD)]


if __name__ == '__main__':
    util.run(globals())
