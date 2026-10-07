"""ROM -> patched ROM -> xdelta.  Usage: .venv/Scripts/python tools/build.py"""
from pathlib import Path

import ndspy.rom

import pak

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'out'


def rom_path() -> Path:
    roms = sorted((ROOT / 'rom').glob('*.nds'))
    if not roms:
        raise SystemExit('put the Japanese ROM in rom/')
    return roms[0]


def load():
    rom = ndspy.rom.NintendoDSRom.fromFile(str(rom_path()))
    return rom, pak.parse(rom.getFileByName('main.pak'))
