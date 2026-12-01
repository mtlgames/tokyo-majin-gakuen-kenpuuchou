"""Collect scene and card contact sheets into work/qa/flow/sheets/<run>-<n>.png (unique ids for one qa_gate manifest),
then init the manifest. Run after `tools/debug/scenes.py --all` and `tools/debug/warp.py --cards --run 9000`.

    .venv/Scripts/python -X utf8 tools/flowsheets.py
    .venv/Scripts/python -X utf8 tools/vqa.py work/qa/flow/manifest.tsv work/qa/flow/verdicts
"""
import shutil
import subprocess
import sys
from pathlib import Path

from skill import SKILL

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'work/qa/flow/sheets'
OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob('*.png'):
    f.unlink()
# only scenes still in scenes.tsv: work/qa/scenes also holds old probe runs from earlier builds
names = [l.split('\t')[0] for l in (ROOT / 'tools/debug/scenes.tsv').read_text(encoding='utf-8').splitlines()
         if l and not l.startswith('#')]
for run in [*(ROOT / 'work/qa/scenes' / n for n in names), ROOT / 'work/qa/warp/cards']:
    for f in sorted(run.glob('sheet*.png')):
        shutil.copyfile(f, OUT / f'{run.name}-{f.stem[5:]}.png')
MAN = ROOT / 'work/qa/flow/manifest.tsv'
if MAN.exists():
    subprocess.run([sys.executable, '-X', 'utf8', ROOT / 'tools/prune_manifest.py', MAN], check=True)
sys.exit(subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'init',
                         str(ROOT / 'work/qa/flow/manifest.tsv'), str(OUT), '--glob', '*.png']).returncode)
