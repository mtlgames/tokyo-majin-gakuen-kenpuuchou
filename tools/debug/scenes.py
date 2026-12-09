"""Scene warps by story step (docs/re/debug-tool.md): New Game plays a short script (s004 from its last line)
while tools/debug/step.lua holds SAVE+6 at STEP-1; when it ends the game starts STEP the way it normally would.

    .venv/Scripts/python -X utf8 tools/debug/scenes.py --list
    .venv/Scripts/python -X utf8 tools/debug/scenes.py schedule [more names] [--frames 6000] [--no-build]
    .venv/Scripts/python -X utf8 tools/debug/scenes.py --step 108          # any step, unnamed
    .venv/Scripts/python -X utf8 tools/debug/scenes.py --step 220 --name x --route "@detour;6 t44,98;300 -"
    .venv/Scripts/python -X utf8 tools/debug/scenes.py --all               # every row; final shots in work/qa/scenes/_all/
Shots + sheet in work/qa/scenes/<name>/ (emptied first). Debug build only (build/debug.nds); never ship.
"""
import argparse
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import build
import pak
import warp
from skill import SKILL

TAP = warp.TAP
FROM = 1300     # New Game has reset the step by then (f999) and s004 is running
THEN_AT = 3000  # schedule/prep screens are up by ~f2400; a scene's follow-up route (scenes.tsv column 4) starts here


def scenes():
    rows = [l.split('\t') for l in (HERE / 'scenes.tsv').read_text(encoding='utf-8').splitlines()
            if l and not l.startswith('#')]
    r6 = lambda r: (r + [''] * 6)[:6]
    t = {r[0]: (int(r[1]), *r6(r)[2:]) for r in rows}
    for k, (s, note, then, win, extra) in list(t.items()):
        t[k] = (s, note, expand(then, t), win, extra.split())   # column 6: extra emu.py args (poke.lua, WIN_ALL)
    return t


def expand(then: str, table: dict) -> str:
    """Route "@other;..." = other's route, then the rest; "6 t128,96|300 -*40" = those two steps 40 times."""
    if then.startswith('@'):
        ref, _, rest = then[1:].partition(';')
        then = table[ref][2] + ';' + rest
    return ';'.join(';'.join([p.rpartition('*')[0].replace('|', ';')] * int(p.rpartition('*')[2]))
                    if '*' in p else p for p in then.split(';'))


REGISTRY = (0x02009B6C, 0x02009CC8)   # arm9 (screen key hash, factory) pairs, docs/re/debug-tool.md "Screens"


def make_rom(out: Path, translate: bool = True, markers: bool = False, swap: dict = None):
    rom, p = build.load()
    if translate:   # --orig: the warp alone, to tell the game's own behaviour from ours
        build.patch(p, markers)
        build.namehack.patch_arm9(rom)
        build.movies.swap(rom)
    warp.warp(p, 's004', 's004-0099')
    if swap:   # screen KEY opens FACTORY's screen instead (reach screens the warp can't)
        a9, done = bytearray(rom.arm9), set()
        for x in range(*REGISTRY, 8):
            k = int.from_bytes(a9[x - 0x02000000:x - 0x01FFFFFC], 'little')
            if k in swap:
                a9[x - 0x01FFFFFC:x - 0x01FFFFF8] = swap[k].to_bytes(4, 'little'); done.add(k)
        assert done == set(swap), f'keys not in the registry: {set(swap) - done}'
        rom.arm9 = bytes(a9)
    rom.setFileByName('main.pak', pak.build(p))
    rom.saveToFile(str(out))


def run(rom: Path, name: str, step: int, frames: int, then: str = '', win: str = '', mode: int = None,
        extra: list = (), every: int = 300) -> Path:
    out = build.ROOT / 'work' / 'qa' / 'scenes' / name
    shutil.rmtree(out, ignore_errors=True)   # no stale shots from an earlier, longer run
    out.mkdir(parents=True)
    route = out / 'route.txt'
    taps = THEN_AT if then else frames   # with a follow-up route, tap only until the step's screen is up (~f2400)
    route.write_text(f'{3 * TAP} -\n' + f'6 t128,93\n{TAP - 6} -\n6 t128,55\n{TAP - 6} -\n' * (taps // TAP // 2)
                     + ''.join(s.strip() + '\n' for s in then.split(';') if s.strip()))
    frames = max(frames, sum(int(l.split()[0]) for l in route.read_text().splitlines()))   # long routes need time
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'emu.py'), str(rom), '--out', str(out),
                    '--route', str(route), '--script', str(HERE / 'step.lua'), '--var', f'STEP={step - 1}',
                    '--var', f'FROM={FROM}', '--shot-every', str(every), '--timeout', str(max(300, frames // 8))]
                   + (['--var', f'MODE={mode}'] if mode is not None else [])
                   + (['--script', str(HERE / 'win.lua'), '--var', f'WIN_FROM={win}'] if win else [])
                   + (['--var', 'WIN_OBJ=0x021C822C'] if win and rom.stem.endswith('_orig') else [])  # heap not moved
                   + list(extra),
                   check=True, cwd=build.ROOT)
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'sheet.py'), str(out), '--changed', '0'],
                   check=True, cwd=build.ROOT)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('names', nargs='*')
    ap.add_argument('--step', type=int, help='any story step instead of a named scene')
    ap.add_argument('--route', default='', help='with --step: follow-up route, scenes.tsv syntax (@row, a|b*N)')
    ap.add_argument('--win', default='', help='with --step: frame from which win.lua wins the battle')
    ap.add_argument('--name', help='with --step: output folder name (default stepNNN)')
    ap.add_argument('--mode', type=int, help='with --step: scenario mode SAVE+4 (3-5: side-story set, step at SAVE+8)')
    ap.add_argument('--script', action='append', default=[], help='extra Lua for emu.py (e.g. tools/debug/mode.lua)')
    ap.add_argument('--var', action='append', default=[], help='extra emu.py --var K=V')
    ap.add_argument('--markers', action='store_true', help='marker rows in the untranslated tables (tools/markers.py)')
    ap.add_argument('--spare-first', action='store_true',
                    help='text pairs take the spare font kanji first (glyphs.SPARE), to test them in game')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--all', action='store_true', help='every scenes.tsv row, then one sheet of their final shots')
    ap.add_argument('--frames', type=int, default=6000)
    ap.add_argument('--every', type=int, default=300, help='frames between shots')
    ap.add_argument('--no-build',action='store_true', help='reuse build/debug.nds')
    ap.add_argument('-j', '--jobs', type=int, default=1, help='emulators in parallel')
    ap.add_argument('--orig', action='store_true', help='untranslated ROM (build/debug_orig.nds), out dirs NAME_orig')
    ap.add_argument('--swap', action='append', default=[], metavar='KEY=FACTORY',
                    help='hex: screen KEY builds FACTORY\'s screen (e.g. 9270c54e=0212a714: a Kitan place -> Old School place)')
    ap.add_argument('--suffix', default='', help='appended to every out dir name (stress runs: tools/debug/stress.py)')
    a = ap.parse_args()
    table = scenes()
    if a.all:
        a.names = list(table)
    if a.list or not (a.names or a.step is not None):
        for k, (s, note, *_) in table.items():
            print(f'{k:20s} {s:4d}  {note}')
        return
    jobs = ([(a.name or f'step{a.step:03d}', a.step, expand(a.route, table), a.win, [])] if a.step is not None
            else [(n, *(table[n][i] for i in (0, 2, 3, 4))) for n in a.names])
    rom = build.OUT / ('debug_orig.nds' if a.orig else 'debug.nds')
    if a.orig:
        jobs = [(n + '_orig', *rest) for n, *rest in jobs]
    jobs = [(n + a.suffix, *rest) for n, *rest in jobs]
    if a.spare_first:
        build.glyphs.KEEP_FREE = 10 ** 6   # free[:-KEEP_FREE] is empty: SPARE comes first
    if not a.no_build:
        make_rom(rom, not a.orig, a.markers, {int(k, 16): int(v, 16) for k, v in (s.split('=') for s in a.swap)})
    def one(j):
        try:
            return run(rom, j[0], j[1], a.frames, j[2], j[3], a.mode,
                       j[4] + [x for s in a.script for x in ('--script', str(Path(s).resolve()))]
                       + [x for v in a.var for x in ('--var', v)], a.every)
        except subprocess.CalledProcessError as e:   # a hung or crashed run must not stop the others
            print(f'FAILED {j[0]}: exit {e.returncode}', file=sys.stderr)

    with ThreadPoolExecutor(a.jobs) as ex:   # each run is its own emulator process
        outs = [o for o in ex.map(one, jobs) if o]
    print(*outs, sep='\n')
    failed = len(jobs) - len(outs)
    if a.all:   # tiles are labelled by file name, so copy each final shot to <scene>.png first
        sheet = build.ROOT / 'work' / 'qa' / 'scenes' / '_all'
        shutil.rmtree(sheet, ignore_errors=True)
        sheet.mkdir()
        for o in outs:
            shutil.copy(o / 'final.png', sheet / f'{o.name}.png')
        subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'sheet.py'),
                        *map(str, sorted(sheet.glob('*.png'))), '--out', str(sheet / 'sheet.png')],
                       check=True, cwd=build.ROOT)
    sys.exit(f'{failed} scene(s) failed' if failed else 0)


if __name__ == '__main__':
    main()
