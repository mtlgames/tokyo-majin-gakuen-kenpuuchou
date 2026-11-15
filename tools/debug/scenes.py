"""Scene warps by story step (docs/re/debug-tool.md): New Game plays a short script (s004 from its last line)
while tools/debug/step.lua holds SAVE+6 at STEP-1; when it ends the game starts STEP the way it normally would.

    .venv/Scripts/python -X utf8 tools/debug/scenes.py --list
    .venv/Scripts/python -X utf8 tools/debug/scenes.py schedule [more names] [--frames 6000] [--no-build]
    .venv/Scripts/python -X utf8 tools/debug/scenes.py --step 108          # any step, unnamed
Shots + sheet in work/qa/scenes/<name>/. Debug build only (build/debug.nds); never ship.
"""
import argparse
import subprocess
import sys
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
    return {r[0]: (int(r[1]), r[2] if len(r) > 2 else '', r[3] if len(r) > 3 else '', r[4] if len(r) > 4 else '')
            for r in rows}


def make_rom(out: Path):
    rom, p = build.load()
    build.patch(p)
    build.namehack.patch_arm9(rom)
    warp.warp(p, 's004', 's004-0099')
    rom.setFileByName('main.pak', pak.build(p))
    rom.saveToFile(str(out))


def run(rom: Path, name: str, step: int, frames: int, then: str = '', win: str = '') -> Path:
    out = build.ROOT / 'work' / 'qa' / 'scenes' / name
    out.mkdir(parents=True, exist_ok=True)
    route = out / 'route.txt'
    taps = THEN_AT if then else frames   # with a follow-up route, tap only until the step's screen is up (~f2400)
    route.write_text(f'{3 * TAP} -\n' + f'6 t128,93\n{TAP - 6} -\n6 t128,55\n{TAP - 6} -\n' * (taps // TAP // 2)
                     + ''.join(s.strip() + '\n' for s in then.split(';') if s.strip()))
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'emu.py'), str(rom), '--out', str(out),
                    '--route', str(route), '--script', str(HERE / 'step.lua'), '--var', f'STEP={step - 1}',
                    '--var', f'FROM={FROM}', '--shot-every', '300', '--timeout', str(max(300, frames // 12))]
                   + (['--script', str(HERE / 'win.lua'), '--var', f'WIN_FROM={win}'] if win else []),
                   check=True, cwd=build.ROOT)
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'sheet.py'), str(out), '--changed', '0'],
                   check=True, cwd=build.ROOT)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('names', nargs='*')
    ap.add_argument('--step', type=int, help='any story step instead of a named scene')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--frames', type=int, default=6000)
    ap.add_argument('--no-build', action='store_true', help='reuse build/debug.nds')
    a = ap.parse_args()
    table = scenes()
    if a.list or not (a.names or a.step is not None):
        for k, (s, note, _, _) in table.items():
            print(f'{k:20s} {s:4d}  {note}')
        return
    jobs = ([(f'step{a.step:03d}', a.step, '', '')] if a.step is not None
            else [(n, *(table[n][i] for i in (0, 2, 3))) for n in a.names])
    rom = build.OUT / 'debug.nds'
    if not a.no_build:
        make_rom(rom)
    for name, step, then, win in jobs:
        print(name, run(rom, name, step, a.frames, then, win))


if __name__ == '__main__':
    main()
