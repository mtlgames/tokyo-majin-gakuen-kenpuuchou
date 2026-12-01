"""Centring check for scenario choice rows in warp/tour shots (phase 8 inkbox gate).

Finds frames whose bottom screen shows the red choice bar (bar x 17..238, rows every 20 px from y 51, white text)
and runs the skill's inkbox.py on every row holding ink. Exit 1 if any row is off-centre.

    .venv/Scripts/python -X utf8 tools/debug/choiceink.py work/qa/warp/s038 [more dirs]  (default: work/qa/warp/s*)
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from skill import SKILL  # noqa: E402

BAR_X, BAR_W, ROW_Y, ROW_H, PITCH, ROWS = 17, 222, 51, 13, 20, 6


def red(p):
    return p[0] > 150 and p[1] < 90 and p[2] < 90


def rows(im):
    """Bottom-screen choice rows with white ink, or [] if no red bar."""
    bar = any(sum(red(im.getpixel((x, 192 + y))) for x in range(20, 236, 8)) > 16 for y in range(ROW_Y, ROW_Y + PITCH * ROWS))
    if not bar:
        return []
    out = []
    for i in range(ROWS):
        y = 192 + ROW_Y + i * PITCH
        if y + ROW_H > im.height:
            break
        if any(min(im.getpixel((x, yy))) > 200 for yy in range(y, y + ROW_H) for x in range(BAR_X + 4, BAR_X + BAR_W - 4, 2)):
            out.append(f'{BAR_X},{y},{BAR_W},{ROW_H}')
    return out


def main(dirs):
    bad = n = 0
    for d in dirs:
        for f in sorted(Path(d).glob('f*.png')):
            im = Image.open(f).convert('RGB')
            if im.height < 384 or not (rs := rows(im)):
                continue
            n += 1
            r = subprocess.run([sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts' / 'inkbox.py'), str(f), *rs,
                                '--ink', '255,255,255', '--diff', '60'], capture_output=True, text=True)
            if r.returncode == 1:
                bad += 1
                print(f, r.stdout.strip().replace('\n', ' | '))
    print(f'{n} choice frames, {bad} off-centre')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:] or sorted(str(p) for p in (ROOT / 'work/qa/warp').glob('s*'))))
