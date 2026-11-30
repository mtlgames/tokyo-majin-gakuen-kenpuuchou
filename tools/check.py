"""Tests + text lint, the one-command check (the pre-commit hook runs this). Usage: python -X utf8 tools/check.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

for cmd in [*([t] for t in sorted((ROOT / 'tests').glob('test_*.py'))), [ROOT / 'tools' / 'validate.py'],
            [ROOT / 'tools' / 'itemtext.py', 'check'], [ROOT / 'tools' / 'charnames.py', 'check'],
            [ROOT / 'tools' / 'skills.py', 'check'],
            # batch lint on script/en as it stands (work/tl is local, so a clone skips it)
            *([[ROOT / 'tools' / 'batches.py', 'check', *sorted(p.stem for p in (ROOT / 'work/tl').glob('b[0-9]*.tsv')
                                                                if p.stem.isalnum()), '--current']]
              if (ROOT / 'work/tl').is_dir() else [])]:
    r = subprocess.run([sys.executable, '-X', 'utf8', *cmd], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{cmd[0].relative_to(ROOT)} failed:\n{r.stdout}{r.stderr}')
print('check ok')
