"""Replay a play.py session on another build from its in-game save, shooting at the end of chosen steps.

    .venv/Scripts/python -X utf8 tools/debug/replay.py work/playtest/ptA --sav work/states/user-2026-10-24.dsv \
        --steps 17,22,32 --out work/qa/replay_ptA [--rom build/tmgk-en.nds]

Each play.py step reloads a state and idles 90 frames first, so the route keeps those idles; the shot of step N
is taken at the step's last frame (sNNNN.png). Use it to re-check playtest reports after a rebuild (savestates
from older builds go stale).
"""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from skill import SKILL  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('session')
    ap.add_argument('--sav', required=True)
    ap.add_argument('--steps', required=True, help='comma-separated step numbers to shoot')
    ap.add_argument('--out', required=True)
    ap.add_argument('--rom', default=str(ROOT / 'build' / 'tmgk-en.nds'))
    a = ap.parse_args()
    want = sorted(int(s) for s in a.steps.split(','))
    rows = [ln.split('\t') for ln in (Path(a.session) / 'log.tsv').read_text('utf-8').splitlines() if ln.strip()]
    route, frame, shots = [], 0, {}
    for row in rows:
        n = int(row[0])
        if n > want[-1]:
            break
        for part in row[2].split(';'):
            route.append(part)
            frame += int(part.split()[0])
        shots[frame - 1] = n
    cmd = [sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'emu.py'), a.rom, '--out', a.out,
           '--sav', a.sav, '--route-str', ';'.join(route),
           '--shots', ','.join(str(f) for f, n in shots.items() if n in want)]
    r = subprocess.run(cmd)
    out = Path(a.out)
    for f, n in shots.items():
        src = out / f'f{f:06d}.png'
        if n in want and src.exists():
            src.replace(out / f's{n:04d}.png')
    print('shots:', ' '.join(str(out / f's{n:04d}.png') for n in want))
    sys.exit(r.returncode)


if __name__ == '__main__':
    main()
