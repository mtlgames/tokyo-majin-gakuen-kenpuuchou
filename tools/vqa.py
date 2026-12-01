"""Visual-QA runner: one read-only review agent per qa_gate chunk (docs/visual-qa-brief.md), verdict files for the gate.

    python -X utf8 tools/vqa.py MANIFEST VERDICTS_DIR [--agent claude] [--size 6] [-j 3]
    e.g. tools/vqa.py work/qa/tour/manifest.tsv work/qa/tour/verdicts

Each chunk of sheets qa_gate todo lists goes to review_agent.py; the agent's reply must hold one
`id<TAB>ok|issue<TAB>note` line per sheet. Those lines go to VERDICTS_DIR/<first id>.tsv (only ids of the chunk), the
whole reply to VERDICTS_DIR/../vqa_reports/<first id>.md. Ids the reply misses stay todo: run it again.
"""
import argparse
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from skill import SKILL

ROOT = Path(__file__).resolve().parent.parent
PROMPT = """You are an independent visual-QA reviewer for the repo in your working directory (Tokyo Majin Gakuen
Kenpuuchou, NDS, JP->English fan translation). Read-only: you can't run tools or write files, so skip the brief's
zoom/inkbox/scenes steps and read each sheet image whole with the Read tool (read it again if text is small).
Read docs/visual-qa-brief.md first, then glossary.md (in parts, offset/limit about 150 lines; only the Speakers and
name tables matter here). Then read EVERY sheet below. End your reply with one line per sheet, exactly
`id<TAB>ok|issue<TAB>what and where` (a real tab), and nothing after those lines.

{note}Sheets (id<TAB>path):
{chunk}
"""
LINE = re.compile(r'^(\S+)\t(ok|issue)\t?(.*)$', re.M)


def todo(manifest, verdicts, size):
    out = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'todo', str(manifest),
                          str(verdicts), '--size', str(size)], capture_output=True, text=True, encoding='utf-8').stdout
    chunks, cur = [], []
    for ln in out.splitlines():
        if ln.startswith('# chunk'):
            cur = []
            chunks.append(cur)
        elif '\t' in ln and chunks:
            cur.append(ln)
    return [c for c in chunks if c]


def parse(reply, ids):
    return {m[1]: (m[2], m[3].strip()) for m in LINE.finditer(reply) if m[1] in ids}


def run(chunk, verdicts, agent, note=''):
    first = chunk[0].split('\t')[0]
    rep = verdicts.parent / 'vqa_reports' / f'{first}.md'
    r = subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/review_agent.py', agent, '--out', str(rep)],
                       input=PROMPT.format(chunk='\n'.join(chunk), note=note + '\n\n' if note else ''), capture_output=True, text=True,
                       encoding='utf-8', cwd=ROOT)
    if r.returncode or not rep.exists():
        return first, f'failed {r.stderr[-200:]}'
    got = parse(rep.read_text('utf-8'), {ln.split('\t')[0] for ln in chunk})
    if got:
        (verdicts / f'{first}.tsv').write_text(''.join(f'{i}\t{v}\t{n}\n' for i, (v, n) in got.items()), 'utf-8',
                                               newline='\n')
    bad = [i for i, (v, _) in got.items() if v == 'issue']
    return first, f'{len(got)}/{len(chunk)} verdicts, {len(bad)} issue {" ".join(bad)}'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest', type=Path)
    ap.add_argument('verdicts', type=Path)
    ap.add_argument('--agent', default='claude')
    ap.add_argument('--size', type=int, default=6)
    ap.add_argument('-j', type=int, default=3)
    ap.add_argument('--note', default='', help='extra context for the reviewer (e.g. what a stress run pokes)')
    a = ap.parse_args()
    a.verdicts.mkdir(parents=True, exist_ok=True)
    (a.verdicts.parent / 'vqa_reports').mkdir(exist_ok=True)
    chunks = todo(a.manifest, a.verdicts, a.size)
    print(len(chunks), 'chunks', flush=True)
    with ThreadPoolExecutor(a.j) as ex:
        for first, res in ex.map(lambda c: run(c, a.verdicts, a.agent, a.note), chunks):
            print(first, res, flush=True)


if __name__ == '__main__':
    assert parse('x\ns1-00\tok\t\ns1-01\tissue\tf1 Japanese\nzz\tok\t', {'s1-00', 's1-01'}) == \
        {'s1-00': ('ok', ''), 's1-01': ('issue', 'f1 Japanese')}
    main()
