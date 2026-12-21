"""ROM -> patched ROM -> xdelta.  Usage: .venv/Scripts/python tools/build.py"""
from pathlib import Path

import ndspy.rom
from ndspy._common import crc16

import banners
import bgtext
import charnames
import chattext
import choicetext
import check_rom
import combotext
import fixedtext
import movies
import musictext
import emotions
import encyclopedia
import itemcards
import itemtext
import font
import glyphs
import namehack
import pak
import popups
import scenario
import seals
import signboards
import skills
import sysmsg
import uitext
import validate

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'build'


def rom_path() -> Path:
    roms = sorted((ROOT / 'rom').glob('*.nds'))
    if not roms:
        raise SystemExit('put the Japanese ROM in rom/')
    return roms[0]


def load():
    rom = ndspy.rom.NintendoDSRom.fromFile(str(rom_path()))
    return rom, pak.parse(rom.getFileByName('main.pak'))


import subprocess


TEXT_LEAVES = [(0, 8, 9), (0, 6, 229), (0, 6, 230), (2, 9, 6), (3, 2), (3, 3), (3, 4, 0), (3, 6, 0)]


def leaves(p, path):
    e = pak.entry(p, path)
    if getattr(e.data, 'entries', None) is None:
        yield pak.read(p, path)
        return
    for i in range(len(e.data.entries)):
        yield from leaves(p, path + (i,))


def spare_codes(p, used: set) -> list:
    """JIS level-2 kanji the text fonts have but no Japanese text uses (script/ja, script/*.json, gfx transcriptions,
    the Japanese kept in script/en, raw description and name leaves): pair codes once the free pool runs out.
    Call on the unpatched pak. ponytail: text not extracted yet is not in the corpus; a spare kanji in it would
    print as letters, so new extractions shrink this list (and move later pair codes)."""
    seen = set()
    for f in [*(ROOT / 'script').glob('*/*.json'), *(ROOT / 'script').glob('*.json'), *(ROOT / 'gfx').glob('*.json')]:
        seen.update(f.read_text('utf-8'))
    for path in TEXT_LEAVES:
        for d in leaves(p, path):
            seen.update(d.decode('cp932', 'ignore'))
    out = []
    for cp in sorted(used):
        try:
            b = chr(cp).encode('cp932')
        except UnicodeEncodeError:
            continue
        if len(b) == 2 and 0x989F <= int.from_bytes(b, 'big') <= 0xEAA4 and chr(cp) not in seen:
            out.append(chr(cp))
    return out


def patch(p, markers: bool = False):
    """markers: debug ROMs only, the tables in tools/markers.py get "[id] quick brown fox" rows (phase 5)."""
    glyphs.RESERVED = font.used_codes(p)          # pair codes must not collide with real glyphs
    fonts = set(glyphs.RESERVED)
    glyphs.RESERVED |= {ord(c) for c in namehack.MARKERS.values()}   # ... nor with the name markers
    glyphs.RESERVED |= charnames.pick_marks()
    marks = glyphs.RESERVED - fonts
    glyphs.SPARE[:] = [c for c in spare_codes(p, fonts) if ord(c) not in marks]   # unused kanji, after the pool
    namehack.pin_pairs()                                             # typed-name pair codes, as saves hold them
    scenario.insert_all(p, ROOT / 'script', validate.speakers())     # assigns glyphs.PAIRS
    sysmsg.patch(p)                                                  # system dialogs
    encyclopedia.patch(p)                                            # dictionary (bottom screen)
    emotions.patch(p)                                                # emotion-cube icons
    bgtext.patch(p)                                                  # chapter title cards, transition screens
    banners.patch(p)                                                 # flaming battle-start banners
    seals.patch(p)                                                   # quiz grade seals F / C / A
    itemcards.patch(p)                                               # item cards (name + description pictures)
    itemtext.patch(p)                                                # item names + descriptions as text
    skills.patch(p)                                                  # technique names + descriptions
    uitext.patch(p)                                                  # config screen, short UI strings
    combotext.patch(p)                                               # combo cut-in captions
    chattext.patch(p)                                                # free-time chats
    fixedtext.patch(p)                                               # Old School cards/briefs, synopses
    musictext.patch(p)                                               # Oboro music player titles/names/lines
    choicetext.patch(p)                                              # choice words in the flow bytecode
    if markers:
        import markers as m
        m.patch(p)
    charnames.prepare()                                              # unit-name pairs (namehack writes the names)
    popups.patch(p)                                                  # popup lines (arm9 ones in namehack)
    scratch = namehack.reserve_pairs()                               # player-name pairs, scratch glyph codes
    namehack.patch_pak(p)                                            # keyboard pages, profile sprites, birthplace
    signboards.patch(p)                                              # destination signboards (vertical)
    # letter pairs get no font glyphs (fonts sit in RAM): namehack's find hook draws them at run time
    fonts = font.patch_all(p, dict.fromkeys(glyphs.PAIRS, ()), scratch, namehack.font_extra())
    print(f'{len(glyphs.PAIRS)} letter pairs; patched fonts:', fonts)


def crc_fill(head: bytes, tail: bytes, want: int) -> bytes:
    """The 2 bytes that make CRC-16 (0xA001, init 0xFFFF) of head + them + tail equal `want`."""
    def back(c, bits):
        for _ in range(bits):
            c = ((c ^ 0xA001) << 1 | 1) if c & 0x8000 else c << 1
        return c
    for b in reversed(tail):
        want = back(want, 8) ^ b
    return (back(want, 16) ^ crc16(head)).to_bytes(2, 'little')


def match_dump(out: Path, jp: Path):
    """Undo what ndspy changes around the data, for flashcarts (issue #1): AKAIO's savelist.bin finds the save type
    by title + game code + header CRC, so the CRC stays the dump's (via 2 reserved zero bytes at 0xBE)."""
    with open(jp, 'rb') as f, open(out, 'r+b') as g:
        want = int.from_bytes(f.read(0x160)[0x15E:], 'little')
        h = g.read(0x15E)
        g.seek(0xBE)
        g.write(crc_fill(h[:0xBE], h[0xC0:], want))
        g.seek(0x15E)
        g.write(want.to_bytes(2, 'little'))
        f.seek(0x1000)                                               # ndspy stores its signature offset here
        g.seek(0x1000)
        g.write(f.read(4))
        g.seek(0, 2)
        g.write(bytes(jp.stat().st_size - g.tell()))                 # ndspy trims; patchaudit counts 0xFF as carried


def main():
    check_rom.check()
    rom, p = load()
    patch(p)
    namehack.patch_arm9(rom)
    movies.swap(rom)                                                 # movie credits (tools/movies.py make)
    rom.setFileByName('main.pak', pak.build(p))
    OUT.mkdir(exist_ok=True)
    (OUT / 'arm9_writes.txt').write_text('\n'.join(namehack.ARM9['log']) + '\n', 'utf-8')
    (OUT / 'pak_writes.txt').write_text(''.join(f'{",".join(map(str, w))}\n' for w in sorted(pak.WRITES)), 'utf-8')
    out = OUT / 'tmgk-en.nds'
    rom.saveToFile(str(out))
    match_dump(out, rom_path())
    subprocess.run(['xdelta3', '-e', '-f', '-s', str(rom_path()), str(out),
                    str(OUT / 'tmgk-en.xdelta')], check=True)
    print('wrote', out)
    import romcheck
    if romcheck.main():
        raise SystemExit('romcheck failed: the build changed bytes outside the allowed ranges')


if __name__ == '__main__':
    main()
