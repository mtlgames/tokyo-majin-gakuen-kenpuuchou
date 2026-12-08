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
PRE = 'tour-'                               # own shot dirs/ROMs: orphan runs of older tours still write sNNN
STALL = 600                                # s without a new shot = hung emulator
LATE_STALL = 50                            # more shots than this before a stall: a fixed in-game hang, no retry
LINEAR = []                                # ['--linear']: blocks run on into every branch (text coverage)


def frames(sid):
    n = sum(1 for m in json.loads((ROOT / 'script/ja' / f'{sid}.json').read_text('utf-8')) if m['text'].strip(' \n　'))
    return int(n * 1.4 * TAP) + 30000       # paged lines and effects take extra taps; warp start ~3000 frames;
                                            # s202's cutscenes ate 10k of a 15.6k budget (a stall ends a done run early)


def warp(py, sid, rom):
    """warp.py --run; kills its tree (DeSmuME too) when no shot lands for STALL s. Returns (rc, output)."""
    shots = ROOT / 'work/qa/warp' / (PRE + sid)
    for f in shots.glob('f*.png'):          # old shots would mix into the pages
        f.unlink()
    log = OUT / 'logs' / f'{sid}.txt'
    log.parent.mkdir(exist_ok=True)
    with open(log, 'w', encoding='utf-8') as fh:
        p = subprocess.Popen([*py, ROOT / 'tools/debug/warp.py', sid, '-o', rom, '--run', str(frames(sid)),
                              '--name', PRE + sid, *LINEAR],
                             cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
        last = time.time()
        while p.poll() is None:
            time.sleep(15)
            last = max([last] + [f.stat().st_mtime for f in shots.glob('f*.png')])
            if time.time() - last > STALL:  # run1-4 emulators hung at frame ~540 for hours
                subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
                p.wait()
                return 'stalled', log.read_text('utf-8', 'replace')
    return p.returncode, log.read_text('utf-8', 'replace')


def tour(sid):
    py = [sys.executable, '-X', 'utf8']
    rom = OUT / 'roms' / f'{PRE}{sid}.nds'
    if any((OUT / 'pages').glob(f'{PRE}{sid}-*.png')):  # paged meanwhile by another tour.py
        return sid, 'ok (already paged)'
    partial, last = '', None
    for attempt in range(4):
        rc, out = warp(py, sid, rom)
        # 0xC0000142 STATUS_DLL_INIT_FAILED: python/DeSmuME could not start (desktop heap full while hung
        # emulators linger; run3 lost 91/96 scripts to it). Transient: wait and retry. A stall retries at once.
        if rc not in (0xC0000142, 'stalled'):
            break
        shots = len(list((ROOT / 'work/qa/warp' / (PRE + sid)).glob('f*.png')))
        # a fixed in-game hang (s076 s104 ~f84k) stalls at the same shot twice, or on the last try: page what we
        # have. A random one (lin2 s122 at 688 of ~1700 shots) gets its retry.
        if rc == 'stalled' and shots > LATE_STALL and (attempt == 3 or last is not None and abs(shots - last) <= 10):
            rc, partial = 0, f' (stalled after {shots} shots, partial)'
            break
        last = shots if rc == 'stalled' else last
        time.sleep(60 * (attempt + 1) if rc != 'stalled' else 5)
    if rc:
        return sid, f'warp failed rc={rc}: ' + out[-300:]
    try:
        rom.unlink(missing_ok=True)
    except PermissionError:     # a just-killed emulator (stall) may still hold it; cleanup only
        pass
    for attempt in range(4):    # boxes.py "failed silently" = the same 0xC0000142 (passes when rerun)
        with BOXES:
            r = subprocess.run([*py, ROOT / 'tools/debug/boxes.py', ROOT / 'work/qa/warp' / (PRE + sid), '--out',
                                OUT / 'pages'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8',
                               errors='replace')
        if r.returncode != 0xC0000142:
            break
        time.sleep(60 * (attempt + 1))
    return sid, 'ok' + partial if not r.returncode else 'boxes failed: ' + (r.stdout + r.stderr)[-300:]


def main():
    global PRE
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*')
    ap.add_argument('-j', type=int, default=4)
    ap.add_argument('--pre', default=PRE, help='shot/page prefix; a new one keeps clear of tours still running')
    ap.add_argument('--linear', action='store_true', help="warp.py --linear: show every branch's lines")
    a = ap.parse_args()
    PRE = a.pre
    LINEAR[:] = ['--linear'] if a.linear else []
    (OUT / 'roms').mkdir(parents=True, exist_ok=True)
    (OUT / 'pages').mkdir(parents=True, exist_ok=True)
    ids = a.ids or [f.stem for f in sorted((ROOT / 'script/ja').glob('s[0-9][0-9][0-9].json'))
                    if f.stem != 's000' and not any((OUT / 'pages').glob(f'{PRE}{f.stem}-*.png'))]
    # longest first, so the pool doesn't end on one long script
    ids.sort(key=frames, reverse=True)
    print(len(ids), 'scripts', flush=True)
    with ThreadPoolExecutor(a.j) as ex:
        for f in as_completed([ex.submit(tour, i) for i in ids]):   # log in finish order
            print(*f.result(), flush=True)


if __name__ == '__main__':
    main()
