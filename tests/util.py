import functools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))


def run(ns):
    for name, fn in list(ns.items()):
        if name.startswith('test_') and callable(fn):
            fn()
            print('ok', name)


def has_rom():
    return any((ROOT / 'rom').glob('*.nds'))


@functools.cache
def main_pak():
    import build
    rom, _ = build.load()
    return bytes(rom.getFileByName('main.pak'))
