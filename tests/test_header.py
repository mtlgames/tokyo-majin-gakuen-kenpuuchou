import tempfile
from pathlib import Path

import util
import build


def test_crc_fill():
    head, tail = bytes(range(190)), bytes(range(158))
    for want in (0, 0xCA72, 0xFFFF):
        assert build.crc16(head + build.crc_fill(head, tail, want) + tail) == want


def test_match_dump():
    with tempfile.TemporaryDirectory() as d:
        jp, out = Path(d) / 'jp', Path(d) / 'out'
        h = bytes(0x15E)
        jp.write_bytes((h + build.crc16(h).to_bytes(2, 'little')).ljust(0x3000, b'\0'))
        out.write_bytes((b'\x01' + bytes(0x15F)).ljust(0x1000, b'\0') + b'ndsp' + b'data')
        build.match_dump(out, jp)
        n = out.read_bytes()
    assert n[0x15E:0x160] == build.crc16(n[:0x15E]).to_bytes(2, 'little') == build.crc16(h).to_bytes(2, 'little')
    assert n[0] == 1 and n[0x1000:0x1008] == b'\0\0\0\0data' and len(n) == 0x3000 and n[-1] == 0


if __name__ == '__main__':
    util.run(globals())
