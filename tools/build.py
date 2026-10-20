"""ROM -> patched ROM -> xdelta.  Usage: .venv/Scripts/python tools/build.py"""
import json
from pathlib import Path

import ndspy.rom

import bgtext
import emotions
import encyclopedia
import itemcards
import font
import glyphs
import namehack
import pak
import scenario
import sysmsg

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


import subprocess


def patch(p):
    glyphs.RESERVED = font.used_codes(p)          # pair codes must not collide with real glyphs
    glossary = json.loads((ROOT / 'glossary.json').read_text('utf-8'))
    scenario.insert_all(p, ROOT / 'text', glossary['speakers'])   # assigns glyphs.PAIRS
    sysmsg.patch(p)                                                  # system dialogs
    encyclopedia.patch(p)                                            # dictionary (bottom screen)
    emotions.patch(p)                                                # emotion-cube icons
    bgtext.patch(p)                                                  # chapter title cards, transition screens
    itemcards.patch(p)                                               # item cards (name + description pictures)
    scratch = namehack.reserve_pairs()                               # player-name pairs, scratch glyph codes
    namehack.patch_pak(p)                                            # keyboard pages, profile sprites, birthplace
    # letter pairs get no font glyphs (fonts sit in RAM): namehack's find hook draws them at run time
    fonts = font.patch_all(p, dict.fromkeys(glyphs.PAIRS, ()), scratch, namehack.font_extra())
    print(f'{len(glyphs.PAIRS)} letter pairs; patched fonts:', fonts)


def main():
    rom, p = load()
    patch(p)
    namehack.patch_arm9(rom)
    rom.setFileByName('main.pak', pak.build(p))
    OUT.mkdir(exist_ok=True)
    out = OUT / 'tmgk-en.nds'
    rom.saveToFile(str(out))
    subprocess.run(['xdelta3', '-e', '-f', '-s', str(rom_path()), str(out),
                    str(OUT / 'tmgk-en.xdelta')], check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
