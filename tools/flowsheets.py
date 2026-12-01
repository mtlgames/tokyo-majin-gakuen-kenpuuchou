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
for run in [*sorted((ROOT / 'work/qa/scenes').glob('*/')), ROOT / 'work/qa/warp/cards']:
    for f in sorted(run.glob('sheet*.png')):
        shutil.copyfile(f, OUT / f'{run.name}-{f.stem[5:]}.png')
sys.exit(subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'init',
                         str(ROOT / 'work/qa/flow/manifest.tsv'), str(OUT), '--glob', '*.png']).returncode)
