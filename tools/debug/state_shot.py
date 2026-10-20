"""Screenshots from a user's DeSmuME savestate, headless (QA fork).

Usage: .venv/Scripts/python -X utf8 tools/debug/state_shot.py STATE.dst OUTDIR "6 t18,23;60 - list;6 t150,41;90 - page" [--rom build/tmgk-en.nds]
Each step: frames, then `tX,Y` (touch the bottom screen for those frames), `kA` (hold a key) or `-`, then an
optional shot name. The screen stays grey after the load until the first input.
The ROM may be newer than the state: files read after the load come from it, but RAM/ITCM code stays the state's.
"""
import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXE = ROOT / 'tools' / 'desmume-qa' / 'DeSmuME.exe'


def steps_lua(spec: str) -> str:
    out = []
    for step in filter(None, (s.strip() for s in spec.split(';'))):
        frames, act, *name = step.split()
        xy = act[1:].split(',') if act.startswith('t') else None
        key = f'"{act[1:]}"' if act.startswith('k') else 'nil'      # kA, kdown, kright: joypad names
        shot = f'"{name[0]}"' if name else 'nil'
        out.append(f'{{{int(frames)}, {xy[0] if xy else "nil"}, {xy[1] if xy else "nil"}, {shot}, {key}}}')
    return 'STEPS = {' + ', '.join(out) + '}\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('state')
    ap.add_argument('out')
    ap.add_argument('steps')
    ap.add_argument('--rom', default=str(ROOT / 'build' / 'tmgk-en.nds'))
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    lua = out / '_run.lua'
    lua.write_text(f'STATE = [[{Path(a.state).resolve()}]]\nOUT = [[{out}\\]]\n' + steps_lua(a.steps)
                   + (Path(__file__).with_name('state_shot.lua')).read_text())
    (out / 'desmume.ini').write_text('')
    subprocess.run([str(EXE), '--ini', str(out / 'desmume.ini'), '--headless', '--disable-limiter',
                    '--disable-sound', '--jit-enable', '--lua', str(lua), str(Path(a.rom).resolve())],
                   cwd=EXE.parent, timeout=600, capture_output=True)
    print('\n'.join(str(p) for p in sorted(out.glob('*.png'))))


if __name__ == '__main__':
    main()
