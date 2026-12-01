"""Drop qa_gate manifest rows whose sheet file is gone (old probe runs), keeping the rest and their changed times.

    python -X utf8 tools/prune_manifest.py work/qa/flow/manifest.tsv
Run after the sheets dir was refreshed, before `qa_gate.py init` re-adds the current sheets.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
m = Path(sys.argv[1])
rows = m.read_text('utf-8').splitlines()
keep = [r for r in rows if (ROOT / r.split('\t')[1].replace('\\', '/')).exists()]
m.write_text(''.join(r + '\n' for r in keep), 'utf-8', newline='\n')
print(f'{len(rows) - len(keep)} dropped, {len(keep)} kept')
