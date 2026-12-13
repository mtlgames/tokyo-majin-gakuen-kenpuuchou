"""Story pass runner: one read-only review agent per story file (docs/story-reviewer-brief.md), verdicts for qa_gate.

    python -X utf8 tools/storyreview.py [--agent claude] [-j 4] [ID ..]   # default: every id qa_gate todo lists

Reports go to work/qa/story/reports/<id>.md; the Assessment word (ok | issue) to work/qa/story/verdicts/<id>.tsv.
Run tools/story.py and `qa_gate.py init work/qa/story/manifest.tsv work/qa/story/chapters --glob "*.txt"` first.
Delta recheck (D38): `--since <commit>` reviews only lines whose English changed since then (none: ok, no review);
`--dry-run` prints each file's DELTA block instead.
"""
import argparse
import hashlib
import json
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
DELTA = """
DELTA RECHECK (ruling D38): this file passed review at {since}, so judge only the lines changed since then (below,
id: old EN -> new EN): Critical/Important only for these lines, anything you notice on untouched lines under Minor,
and Assessment ok unless a changed line has a Critical or Important problem.
{rows}
"""


def old_important(i):
    """The Important section of the report the chapter had before its fix, or None."""
    f = STORY / 'old/reports' / f'{i}.md'
    m = f.exists() and re.search(r'#+\s*Important\s*\n(.*?)(?=\n#+\s)', f.read_text('utf-8'), re.S)
    return m.group(1).strip() if m and m.group(1).strip().lower().rstrip('.') != 'none' else None


def changed(since):
    """id -> (old EN, new EN) for every script/en line whose English differs between <since> and the working tree."""
    names = subprocess.run(['git', 'diff', '--name-only', since, '--', 'script/en'], capture_output=True, text=True,
                           cwd=ROOT, check=True).stdout.split()
    out = {}
    for n in names:
        old = subprocess.run(['git', 'show', f'{since}:{n}'], capture_output=True, cwd=ROOT)
        old = json.loads(old.stdout) if old.returncode == 0 else {}
        new = json.loads((ROOT / n).read_text('utf-8')) if (ROOT / n).exists() else {}
        out.update({k: (old.get(k), new.get(k)) for k in old.keys() | new.keys() if old.get(k) != new.get(k)})
    return out


def delta_rows(i, ch):
    """`id: old -> new` for the changed lines of story file <i>, in file order."""
    ids = dict.fromkeys(re.findall(r'^>>\*? (\S+) \|', (STORY / 'chapters' / f'{i}.txt').read_text('utf-8'), re.M))
    flat = lambda s: '(none)' if s is None else str(s).replace('\n', ' / ')
    return '\n'.join(f'{k}: {flat(ch[k][0])} -> {flat(ch[k][1])}' for k in ids if k in ch)


def todo():
    out = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'todo',
                          str(STORY / 'manifest.tsv'), str(STORY / 'verdicts'), '--size', '1'],
                         capture_output=True, text=True, encoding='utf-8').stdout
    return [ln.split('\t')[0] for ln in out.splitlines() if ln.strip() and '\t' in ln]


def verdict(report):
    m = re.search(r'#+\s*Assessment\s*\**\s*\n+\W*(ok|issue)\b', report, re.I)
    return m.group(1).lower() if m else None


def write_verdict(i, v, note):
    # chapter hash in the note: qa_gate keeps a byte-identical verdict file's first-seen time, so a re-review
    # that writes the same text would read as older than the changed chapter
    h = hashlib.sha1((STORY / 'chapters' / f'{i}.txt').read_bytes()).hexdigest()[:10]
    (STORY / 'verdicts' / f'{i}.tsv').write_text(f'{i}\t{v}\t{note} @{h}\n', 'utf-8', newline='\n')


def run(i, agent, since=None, ch=None, dry=False):
    rep = STORY / 'reports' / f'{i}.md'
    extra = RECHECK.format(id=i, imp=imp) if (imp := old_important(i)) else ''
    if since:  # D38: the delta block replaces the full-review recheck
        rows = delta_rows(i, ch)
        if dry:
            return i, 'dry run', DELTA.format(since=since, rows=rows or '(no changed lines: verdict ok, no review)')
        if not rows:
            write_verdict(i, 'ok', f'delta: no changed lines since {since}')
            return i, 'ok (no changed lines)', ''
        extra = DELTA.format(since=since, rows=rows)
    r = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/review_agent.py', agent, '--out', str(rep)],
                       input=PROMPT.format(id=i) + extra, capture_output=True, text=True, encoding='utf-8', cwd=ROOT)
    if r.returncode or not rep.exists():
        return i, 'failed', r.stderr[-300:]
    v = verdict(rep.read_text('utf-8'))
    if v:
        write_verdict(i, v, f'story pass, reports/{i}.md')
    return i, v or 'no verdict', ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--agent', default='claude')
    ap.add_argument('-j', type=int, default=4)
    ap.add_argument('--since', help='D38 delta recheck: review only lines changed since this commit')
    ap.add_argument('--dry-run', action='store_true', help='with --since: print the DELTA blocks, run nothing')
    a = ap.parse_args()
    if a.dry_run and not a.since:
        ap.error('--dry-run needs --since')
    since =a.since and subprocess.run(['git', 'rev-parse', '--short', a.since], capture_output=True, text=True,
                                       cwd=ROOT, check=True).stdout.strip()
    ch = changed(since) if since else None
    (STORY / 'reports').mkdir(parents=True, exist_ok=True)
    (STORY / 'verdicts').mkdir(parents=True, exist_ok=True)
    ids = a.ids or todo()
    print(len(ids), 'files', flush=True)
    with ThreadPoolExecutor(a.j) as ex:
        for i, v, err in ex.map(lambda i: run(i, a.agent, since, ch, a.dry_run), ids):
            print(i, v, err, flush=True)


if __name__ == '__main__':
    assert verdict('### Assessment\n`ok` (no issues)') == 'ok' and verdict('### Assessment\n**issue** - x') == 'issue'
    main()
