"""ROM-level check of a build against the original (pipeline §Checks, phase 7).

    python -X utf8 tools/romcheck.py [build/tmgk-en.nds]

- NDS level: only main.pak, arm9 and the re-encoded movies (script/movies.json) change (arm7, overlays, other files, banner stay byte-identical); arm9's main
  section changes only inside logged writes (build.py writes build/arm9_writes.txt; namehack.check_writes fails the
  build on overlaps and unlogged bytes), and its only new section is the hook blob at namehack.MAIN_ARENA_LO.
- main.pak: same tree (every leaf path, compression flag), and every changed leaf (decompressed) lies under a
  second-level directory in ALLOWED (each with the build step that owns it) and was written by pak.write
  (build/pak_writes.txt). Prints changed leaves per directory.
- arm9 code hooks: no B/BL in the original arm9 (ARM or Thumb) branches strictly inside a logged `code` span.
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
_ZERO = 'fonts, sysmsg, encyclopedia, emotions, bgtext/banners/itemcards graphics, gfx jobs, chat/combo/ui tables'
ALLOWED = {
    **{(0, d): _ZERO for d in (*range(1, 10), 11, 12, 13, 14, *range(16, 27), 28)},   # not (0,0) (0,10) (0,15) (0,27)
    **{(0, 15, k): 'chapter-end staff roll pages (credpages.py via bgtext)' for k in range(12, 60)},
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
    **{(2, d): 'menus, popups, skills, item text, fonts' for d in (4, 9, 12, 13, 14, 15)},
    **{(3, d): 'item/skill/description leaves, fixedtext' for d in (2, 3, 4, 6)},
}


def walk(p, path=()):
    for i, e in enumerate(p.entries):
        if isinstance(e.data, pak.Pak):
            yield from walk(e.data, path + (i,))
        else:
            yield path + (i,), e


def branch_targets(code: bytes, base: int, lo: int, hi: int):
    """(source, target, target is Thumb) of every ARM B/BL/BLX and Thumb B/Bcc/BL/BLX whose source lies in [lo, hi),
    decoding each aligned word/halfword as if it were code. shortcut: data that decodes as a branch can show up as a
    false hit; waive it in BRANCH_WAIVE if one ever does."""
    for a in range(max(lo, base) & ~3, min(hi, base + len(code) - 4), 4):
        w = int.from_bytes(code[a - base:a - base + 4], 'little')
        if (w >> 25) & 7 == 5:                                      # B/BL (cond != 15) or BLX imm (cond 15, H bit)
            off = ((w & 0xFFFFFF) ^ 0x800000) - 0x800000
            yield a, a + 8 + off * 4 + ((w >> 23) & 2 if w >> 28 == 15 else 0), w >> 28 == 15
    for a in range(max(lo, base) & ~1, min(hi, base + len(code) - 4), 2):
        h = int.from_bytes(code[a - base:a - base + 2], 'little')
        if h >> 11 == 0x1C:                                         # B imm11
            yield a, a + 4 + ((((h & 0x7FF) ^ 0x400) - 0x400) << 1), True
        elif h >> 12 == 0xD and (h >> 8) & 15 < 14:                 # Bcc imm8
            yield a, a + 4 + ((((h & 0xFF) ^ 0x80) - 0x80) << 1), True
        elif h >> 11 == 0x1E:                                       # BL/BLX prefix + suffix
            h2 = int.from_bytes(code[a - base + 2:a - base + 4], 'little')
            if h2 >> 11 in (0x1F, 0x1D):
                off = ((((h & 0x7FF) << 11 | (h2 & 0x7FF)) ^ 0x200000) - 0x200000) << 1
                t = a + 4 + off
                yield (a, t & ~3, False) if h2 >> 11 == 0x1D else (a, t, True)


BRANCH_WAIVE = set()                                                # (source, target) false hits from data


def swallowed(code: bytes, base: int, spans):
    """Branches in the original arm9 (±4 KB around each span) that land strictly inside a span: the hook ate a
    branch target. A word-aligned span of whole words is ARM code (all hooks so far), else Thumb; only branches into
    that instruction set count (a Thumb-decoded halfword pointing into ARM code is data noise)."""
    return [(s, t, a, n) for a, n in spans
            for s, t, th in branch_targets(code, base, a - 0x1000, a + n + 0x1000)
            if a < t < a + n and th == bool(a % 4 or n % 4) and (s, t) not in BRANCH_WAIVE]


def main():
    new_path = sys.argv[1] if len(sys.argv) > 1 else str(build.OUT / 'tmgk-en.nds')
    o = ndspy.rom.NintendoDSRom.fromFile(str(build.rom_path()))
    n = ndspy.rom.NintendoDSRom.fromFile(new_path)
    errs = []
    with open(build.rom_path(), 'rb') as f, open(new_path, 'rb') as g:
        oh, nh = f.read(0x160), g.read(0x160)
    if not oh[0x15E:] == nh[0x15E:] == build.crc16(nh[:0x15E]).to_bytes(2, 'little'):
        errs.append('header CRC is not the dump\'s: flashcarts look the save type up by it (build.match_dump)')
    if o.arm7 != n.arm7:
        errs.append('arm7 changed')
    if len(o.files) != len(n.files):
        errs.append('file count changed')
    pak_id = o.filenames.idOf('main.pak')
    import movies    # re-encoded movies (tools/movies.py) may differ, as built
    owned = {pak_id} | {o.filenames.idOf(m) for m in movies.spec()}
    errs += [f'file {i} changed' for i in range(len(o.files)) if i not in owned and o.files[i] != n.files[i]]
    for m in movies.spec():
        was, now = (bytes(r.files[o.filenames.idOf(m)]) for r in (o, n))
        if now != (movies.WORK / m / 'patched.mods').read_bytes():
            errs.append(f'{m}: not the patched movie')
        errs += [f'{m}: {e}' for e in movies.sound_faults(was, movies.picture_ends(was), now, movies.picture_ends(now))]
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
    spans = []
    for ln in log.read_text('utf-8').split('\n') if log.exists() else []:
        if ln:
            a, k = int(ln.split()[0], 16) - 0x02000000, int(ln.split()[1])
            cover[a:a + k] = b'\1' * k
            if ln.split()[2] == 'code':
                spans.append((a + 0x02000000, k))
    errs += [f'arm9 code write {a:#x}+{n}: branch at {s:#x} lands inside it at {t:#x}'
             for s, t, a, n in swallowed(om, 0x02000000, spans)]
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
    fixed = lambda keys: {k for k in keys if k[:2] != (1, 7)}      # the encyclopedia is rebuilt with new leaves (D45)
    if fixed(ol) != fixed(nl):
        errs.append(f'pak tree changed: {len(fixed(ol) - fixed(nl))} leaves gone, {len(fixed(nl) - fixed(ol))} new')
    wlog = build.OUT / 'pak_writes.txt'
    written = {tuple(map(int, ln.split(','))) for ln in wlog.read_text('utf-8').split()} if wlog.exists() else set()
    per = collections.Counter()
    for path in ol.keys() & nl.keys():
        if ol[path].flag != nl[path].flag:
            errs.append(f'pak {path}: compression flag changed')
        if ol[path].data == nl[path].data or pak.read(op, path) == pak.read(np_, path):
            continue
        top = next((d for d in ALLOWED if path[:len(d)] == d), None)
        if top is None:
            errs.append(f'pak {path}: changed outside ALLOWED')
        if path not in written:
            errs.append(f'pak {path}: changed but not in build/pak_writes.txt (no pak.write logged it)')
        per[path[:2]] += 1
    for d, c in sorted(per.items()):
        print(f'  pak {d}: {c} leaves changed')
    for e in errs:
        print('ERROR', e)
    print('romcheck ok' if not errs else f'{len(errs)} errors')
    return 1 if errs else 0


def _selftest():
    from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM, KS_MODE_THUMB
    for mode, src in ((KS_MODE_ARM, 'b #0x2000100; bl #0x2000100; blx #0x2000102'),
                      (KS_MODE_THUMB, 'b #0x2000100; beq #0x2000100; bl #0x2000100')):
        code = bytes(Ks(KS_ARCH_ARM, mode).asm(src, 0x02000000)[0])
        hits = {t for _, t, _ in branch_targets(code + bytes(8), 0x02000000, 0x02000000, 0x02000000 + len(code))}
        assert 0x2000100 in hits, (mode, sorted(map(hex, hits)))
        span = (0x20000FC, 8) if mode == KS_MODE_ARM else (0x20000FE, 6)
        assert len(swallowed(code + bytes(8), 0x02000000, [span])) >= 2, mode


if __name__ == '__main__':
    _selftest()
    sys.exit(main())
