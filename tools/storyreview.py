"""Story pass runner: one read-only review agent per story file (docs/story-reviewer-brief.md), verdicts for qa_gate.

    python -X utf8 tools/storyreview.py [--agent claude] [-j 4] [ID ..]   # default: every id qa_gate todo lists

Reports go to work/qa/story/reports/<id>.md; the Assessment word (ok | issue) to work/qa/story/verdicts/<id>.tsv.
Run tools/story.py and `qa_gate.py init work/qa/story/manifest.tsv work/qa/story/chapters --glob "*.txt"` first.
"""
import argparse
import hashlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from skill import SKILL

ROOT = Path(__file__).resolve().parent.parent
STORY = ROOT / 'work/qa/story'
PROMPT = """You are an independent story reviewer for the repo in your working directory (Tokyo Majin Gakuen
Kenpuuchou, NDS, JP->English fan translation). Read-only. Follow docs/story-reviewer-brief.md exactly (read it first).
Read every file in parts with offset/limit (about 150 lines at a time): whole-file reads of long files come back as a
stub. Read docs/synopsis.md, docs/style-reference.md and the rulings at the top of glossary.md, then ALL of the story
file below, in passes. End with the brief's report; its Assessment must start with the word ok or issue.

Story file: work/qa/story/chapters/{id}.txt
"""
RECHECK = """
This file changed after an earlier review (work/qa/story/old/reports/{id}.md). Review it in full as above, and also
say under each of that review's Important findings below whether the current text fixes it (an unfixed one stays
Important):
{imp}
"""


def old_important(i):
    """The Important section of the report the chapter had before its fix, or None."""
    f = STORY / 'old/reports' / f'{i}.md'
    m = f.exists() and re.search(r'#+\s*Important\s*\n(.*?)(?=\n#+\s)', f.read_text('utf-8'), re.S)
    return m.group(1).strip() if m and m.group(1).strip().lower().rstrip('.') != 'none' else None


def todo():
    out = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'todo',
                          str(STORY / 'manifest.tsv'), str(STORY / 'verdicts'), '--size', '1'],
                         capture_output=True, text=True, encoding='utf-8').stdout
    return [ln.split('\t')[0] for ln in out.splitlines() if ln.strip() and '\t' in ln]


def verdict(report):
    m = re.search(r'#+\s*Assessment\s*\**\s*\n+\W*(ok|issue)\b', report, re.I)
    return m.group(1).lower() if m else None


def run(i, agent):
    rep = STORY / 'reports' / f'{i}.md'
    r = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/review_agent.py', agent, '--out', str(rep)],
                       input=PROMPT.format(id=i) + (RECHECK.format(id=i, imp=imp) if (imp := old_important(i)) else ''),
                       capture_output=True, text=True, encoding='utf-8', cwd=ROOT)
    if r.returncode or not rep.exists():
        return i, 'failed', r.stderr[-300:]
    v = verdict(rep.read_text('utf-8'))
    if v:
        # chapter hash in the note: qa_gate keeps a byte-identical verdict file's first-seen time, so a re-review
        # that writes the same text would read as older than the changed chapter
        h = hashlib.sha1((STORY / 'chapters' / f'{i}.txt').read_bytes()).hexdigest()[:10]
        (STORY / 'verdicts' / f'{i}.tsv').write_text(f'{i}\t{v}\tstory pass, reports/{i}.md @{h}\n', 'utf-8',
                                                     newline='\n')
    return i, v or 'no verdict', ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--agent', default='claude')
    ap.add_argument('-j', type=int, default=4)
    a = ap.parse_args()
    (STORY / 'reports').mkdir(parents=True, exist_ok=True)
    (STORY / 'verdicts').mkdir(parents=True, exist_ok=True)
    ids = a.ids or todo()
    print(len(ids), 'files', flush=True)
    with ThreadPoolExecutor(a.j) as ex:
        for i, v, err in ex.map(lambda i: run(i, a.agent), ids):
            print(i, v, err, flush=True)


if __name__ == '__main__':
    assert verdict('### Assessment\n`ok` (no issues)') == 'ok' and verdict('### Assessment\n**issue** - x') == 'issue'
    main()
