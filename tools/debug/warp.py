"""Debug build that warps New Game to any scenario script, optionally to a message inside it.

    .venv/Scripts/python -X utf8 tools/debug/warp.py --list
    .venv/Scripts/python -X utf8 tools/debug/warp.py s004 [--at s004-0020] [--run 6000] [-o out/debug.nds]

New Game plays script pair (s002 text, 003 flow). This copies the chosen pair (translated
text included) over that slot. --at turns every earlier message and wait into a 'w1' no-op,
so the game races through effects and branch labels to that message. The flow bytecode still
picks branches: a target in an untaken branch shows the next message on the taken path.
--run boots the build headless (DeSmuME QA fork) and taps through. Debug only; never ship.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build
import pak
import scenario

START = 2       # New Game's script slot in PAK (1,10)
WAIT = re.compile(rb'ws?\d+|o[nrapb]')     # waits; o* = player profile prompts (name, nickname...)


def skip_to(data: bytes, sid: str, mid: str) -> bytes:
    """Earlier dialogue, waits and profile prompts become 'w1'; labels, effects and line count stay."""
    msgs = scenario.parse(data, sid)
    first = next(m.first for m in msgs if m.id == mid)
    lines = data.split(b'\r\n')
    dead = {i for m in msgs if m.first < first for i in range(m.first, m.last + 1)}
    for i in range(first):
        body = lines[i].rstrip(b'\r')
        if i in dead or WAIT.fullmatch(body):
            lines[i] = b'w1' + lines[i][len(body):]
    return b'\r\n'.join(lines)


def warp(p, sid: str, mid: str | None = None):
    n = int(sid.lstrip('s'))
    assert n % 2 == 0, 'text scripts have even ids'
    for k in (0, 1):                # text, then its flow bytecode
        src = pak.entry(p, scenario.SCRIPTS + (n + k,))
        dst = pak.entry(p, scenario.SCRIPTS + (START + k,))
        dst.flag, dst.data = src.flag, src.data
    if mid:
        path = scenario.SCRIPTS + (START,)
        pak.write(p, path, skip_to(pak.read(p, path), sid, mid))


def scene_list(p):
    for _, sid, data in scenario.scripts(p):
        msgs = scenario.parse(data, sid)
        en = (build.ROOT / 'text' / 'en' / f'{sid}.json').exists()
        first = msgs[0].text.split('\n')[0] if msgs else ''
        print(sid, f'{len(msgs):5d} msgs', 'EN' if en else 'ja', msgs[0].speaker if msgs else '', first)


def run(rom: str, name: str, frames: int):
    """Cold boot, tap the title and every text box; shots + contact sheet in work/qa/warp/<name>."""
    out = build.ROOT / 'work' / 'qa' / 'warp' / name
    out.mkdir(parents=True, exist_ok=True)
    route = out / 'route.txt'
    route.write_text('600 -\n' + '6 t128,93\n114 -\n' * (frames // 120))
    emu = build.ROOT / '.claude' / 'skills' / 'translate-retro-game' / 'scripts' / 'emu.py'
    subprocess.run([sys.executable, '-X', 'utf8', str(emu), rom, '--out', str(out), '--route', str(route),
                    '--shot-every', '60', '--sheet'], check=True, cwd=build.ROOT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('script', nargs='?', help='text script id, e.g. s004')
    ap.add_argument('--at', help='message id to start at, e.g. s004-0020')
    ap.add_argument('--list', action='store_true', help='list scripts: message count, translated?, first line')
    ap.add_argument('--run', type=int, metavar='FRAMES', help='then boot it headless for FRAMES, tapping through')
    ap.add_argument('-o', '--out', default=str(build.OUT / 'debug.nds'))
    a = ap.parse_args()
    rom, p = build.load()
    if a.list or not a.script:
        return scene_list(p)
    build.patch(p)
    warp(p, a.script, a.at)
    rom.setFileByName('main.pak', pak.build(p))
    rom.saveToFile(a.out)
    print('wrote', a.out)
    if a.run:
        run(a.out, a.at or a.script, a.run)


if __name__ == '__main__':
    main()
