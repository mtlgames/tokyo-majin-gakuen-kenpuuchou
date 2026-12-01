"""Phase-8 dialogue tour: warp to every scenario script, tap through it headless, page the box crops for visual QA.

    .venv/Scripts/python -X utf8 tools/tour.py [-j 4] [sNNN ..]      # default: every script but s000
    python -X utf8 $SKILL/scripts/qa_gate.py init work/qa/tour/manifest.tsv work/qa/tour/pages --glob "*.png"

Per script: tools/debug/warp.py sNNN -o work/qa/tour/roms/sNNN.nds --run F (F from the message count), shots in
work/qa/warp/sNNN, then tools/debug/boxes.py pages into work/qa/tour/pages/sNNN-NN.png. The flow bytecode picks
branches, so a run shows the taken path only (textcover lists the rest). A script whose pages exist is skipped
unless named. Debug ROMs only; never ship them.
"""
import argparse
import json
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'work/qa/tour'
TAP = 180                                   # warp.TAP
BOXES = threading.Lock()


def frames(sid):
    n = sum(1 for m in json.loads((ROOT / 'script/ja' / f'{sid}.json').read_text('utf-8')) if m['text'].strip(' \n　'))
    return int(n * 1.4 * TAP) + 6000        # paged lines and effects take extra taps; warp start ~3000 frames


def tour(sid):
    py = [sys.executable, '-X', 'utf8']
    rom = OUT / 'roms' / f'{sid}.nds'
    for attempt in range(4):
        r = subprocess.run([*py, ROOT / 'tools/debug/warp.py', sid, '-o', rom, '--run', str(frames(sid))],
                           cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
        # 0xC0000142 STATUS_DLL_INIT_FAILED: python/DeSmuME could not start (desktop heap full while hung
        # emulators linger; run3 lost 91/96 scripts to it). Transient: wait and retry.
        if r.returncode != 0xC0000142:
            break
        time.sleep(60 * (attempt + 1))
    if r.returncode:
        return sid, f'warp failed rc={r.returncode}: ' + (r.stdout + r.stderr)[-300:]
    rom.unlink(missing_ok=True)
    with BOXES:     # boxes.py failed silently when several ran at once (s098/s118/s144 passed alone)
        r = subprocess.run([*py, ROOT / 'tools/debug/boxes.py', ROOT / 'work/qa/warp' / sid, '--out', OUT / 'pages'],
                           cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return sid, 'ok' if not r.returncode else 'boxes failed: ' + (r.stdout + r.stderr)[-300:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*')
    ap.add_argument('-j', type=int, default=4)
    a = ap.parse_args()
    (OUT / 'roms').mkdir(parents=True, exist_ok=True)
    (OUT / 'pages').mkdir(parents=True, exist_ok=True)
    ids = a.ids or [f.stem for f in sorted((ROOT / 'script/ja').glob('s[0-9][0-9][0-9].json'))
                    if f.stem != 's000' and not any((OUT / 'pages').glob(f'{f.stem}-*.png'))]
    # longest first, so the pool doesn't end on one long script
    ids.sort(key=frames, reverse=True)
    print(len(ids), 'scripts', flush=True)
    with ThreadPoolExecutor(a.j) as ex:
        for f in as_completed([ex.submit(tour, i) for i in ids]):   # log in finish order
            print(*f.result(), flush=True)


if __name__ == '__main__':
    main()
