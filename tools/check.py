"""Tests + text lint, the one-command check (the pre-commit hook runs this). Usage: python -X utf8 tools/check.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from skill import SKILL  # noqa: E402

for cmd in [*([t] for t in sorted((ROOT / 'tests').glob('test_*.py'))), [ROOT / 'tools' / 'validate.py'],
            [ROOT / 'tools' / 'itemtext.py', 'check'], [ROOT / 'tools' / 'charnames.py', 'check'],
            [ROOT / 'tools' / 'skills.py', 'check'],
            # width gate + coverage on the text export (no build needed)
            [ROOT / 'tools' / 'textexport.py'], [ROOT / 'tools' / 'coverage.py'],
            [Path(SKILL) / 'scripts' / 'boxes.py', ROOT / 'work/text.tsv', ROOT / 'docs/boxes.tsv'],
            # batch lint on script/en as it stands (work/tl is local, so a clone skips it)
            *([[ROOT / 'tools' / 'batches.py', 'check', *sorted(p.stem for p in (ROOT / 'work/tl').glob('b[0-9]*.tsv')
                                                                if p.stem.isalnum()), '--current']]
              if (ROOT / 'work/tl').is_dir() else [])]:
    r = subprocess.run([sys.executable, '-X', 'utf8', *cmd], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{Path(cmd[0]).name} failed:\n{r.stdout}{r.stderr}')
print('check ok')
