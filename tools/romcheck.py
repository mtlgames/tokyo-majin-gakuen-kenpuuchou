"""ROM-level check of a build against the original (pipeline §Checks, phase 7).

    python -X utf8 tools/romcheck.py [build/tmgk-en.nds]

- NDS level: only main.pak and arm9 change (arm7, overlays, other files, banner stay byte-identical); arm9's main
  section changes only inside logged writes (build.py writes build/arm9_writes.txt; namehack.check_writes fails the
  build on overlaps and unlogged bytes), and its only new section is the hook blob at namehack.MAIN_ARENA_LO.
- main.pak: same tree (every leaf path, compression flag), and every changed leaf (decompressed) lies under a
  directory in ALLOWED, each with the build step that owns it. Prints changed leaves per directory.
Exit 1 on any failure.
"""
import collections
import sys
from pathlib import Path

import ndspy.rom

import build
import namehack
import pak

# directory prefix -> owner; a changed leaf outside these fails (pak paths, docs/re/README.md)
ALLOWED = {
    (0,): 'fonts, sysmsg, encyclopedia, emotions, bgtext/banners/itemcards graphics, gfx jobs, chat/combo/ui tables',
    (1, 1): 'redrawn sprite text (redraw.py)',
    (1, 2): 'goods cards (itemcards.py)',
    (1, 3): 'item cards 0-147 (itemcards.py)',
    (1, 4): 'item cards 148-282 (itemcards.py)',
    (1, 5): 'transition screens (bgtext.py)',
    (1, 6): 'chapter title cards, banners (bgtext.py, banners.py)',
    (1, 7): 'encyclopedia (encyclopedia.py)',
    (1, 8): 'fonts (font.patch_all)',
    (1, 9): 'emotion cube art (emotions.py)',
    (1, 10): 'scenario text + flow (scenario.insert_all, choicetext)',
    (2,): 'menus, popups, skills, item text, fonts',
    (3,): 'item/skill/description leaves, fixedtext',
}


def walk(p, path=()):
    for i, e in enumerate(p.entries):
        if isinstance(e.data, pak.Pak):
            yield from walk(e.data, path + (i,))
        else:
            yield path + (i,), e


def main():
    new_path = sys.argv[1] if len(sys.argv) > 1 else str(build.OUT / 'tmgk-en.nds')
    o = ndspy.rom.NintendoDSRom.fromFile(str(build.rom_path()))
    n = ndspy.rom.NintendoDSRom.fromFile(new_path)
    errs = []
    if o.arm7 != n.arm7:
        errs.append('arm7 changed')
    if len(o.files) != len(n.files):
        errs.append('file count changed')
    pak_id = o.filenames.idOf('main.pak')
    errs += [f'file {i} changed' for i in range(len(o.files)) if i != pak_id and o.files[i] != n.files[i]]
    for k in ('arm9OverlayTable', 'arm7OverlayTable', 'iconBanner', 'name', 'idCode', 'arm9EntryAddress'):
        if getattr(o, k) != getattr(n, k):
            errs.append(f'header {k} changed')
    oa, na = o.loadArm9(), n.loadArm9()
    om = {s.ramAddress: s for s in oa.sections}
    for s in na.sections:
        if s.ramAddress not in om:
            if s.ramAddress != namehack.MAIN_ARENA_LO:
                errs.append(f'arm9: unexpected new section at {s.ramAddress:#x}')
        elif s.ramAddress != 0x02000000 and s.data != om[s.ramAddress].data:
            errs.append(f'arm9 section {s.ramAddress:#x} changed')
    om, nm = om[0x02000000].data, next(s for s in na.sections if s.ramAddress == 0x02000000).data
    log = build.OUT / 'arm9_writes.txt'
    cover = bytearray(len(nm))
    for ln in log.read_text('utf-8').split('\n') if log.exists() else []:
        if ln:
            a, k = int(ln.split()[0], 16) - 0x02000000, int(ln.split()[1])
            cover[a:a + k] = b'\1' * k
    # module params (autoload list, bss, compressed end, sdk: 8 words before the nitro-code magic) are ndspy's to
    # rewrite when it saves the new autoload block
    m = om.find(bytes.fromhex('DEC00621'))
    assert m > 0, 'arm9 module params not found'
    cover[m - 0x20:m] = b'\1' * 0x20
    bad = [i for i in range(min(len(om), len(nm))) if om[i] != nm[i] and not cover[i]]
    if len(om) != len(nm) or bad:
        errs.append(f'arm9 main: {len(bad)} bytes changed outside build/arm9_writes.txt (size {len(om)} -> {len(nm)})')

    op, np_ = pak.parse(o.files[pak_id]), pak.parse(n.files[pak_id])
    ol, nl = dict(walk(op)), dict(walk(np_))
    if ol.keys() != nl.keys():
        errs.append(f'pak tree changed: {len(ol.keys() - nl.keys())} leaves gone, {len(nl.keys() - ol.keys())} new')
    per = collections.Counter()
    for path in ol.keys() & nl.keys():
        if ol[path].flag != nl[path].flag:
            errs.append(f'pak {path}: compression flag changed')
        if ol[path].data == nl[path].data or pak.read(op, path) == pak.read(np_, path):
            continue
        top = next((d for d in ALLOWED if path[:len(d)] == d), None)
        if top is None:
            errs.append(f'pak {path}: changed outside ALLOWED')
        per[path[:2]] += 1
    for d, c in sorted(per.items()):
        print(f'  pak {d}: {c} leaves changed')
    for e in errs:
        print('ERROR', e)
    print('romcheck ok' if not errs else f'{len(errs)} errors')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
