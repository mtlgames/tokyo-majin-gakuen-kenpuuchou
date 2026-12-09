"""Debug build that warps New Game to any scenario script, optionally to a message inside it.

    .venv/Scripts/python -X utf8 tools/debug/warp.py --list
    .venv/Scripts/python -X utf8 tools/debug/warp.py s004 [--at s004-0020] [--run 6000] [-o build/debug.nds]
    .venv/Scripts/python -X utf8 tools/debug/warp.py --cards --run 9000   # all 34 chapter title cards by ~f8500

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
TAP = 180       # frames per tap in --run; 120 cut long lines off mid-typing
WAIT = re.compile(rb'ws?\d+')
PROMPT = re.compile(rb'o[nrapb](?:[\x81-\xfc].*)?')   # player profile prompts (name, nickname...), maybe a JP comment (s146 'oaあだ名入力画面へ'); defaults are prefilled


def skip_to(data: bytes, sid: str, mid: str | None) -> bytes:
    """Profile prompts, and before mid every message and wait, become 'w1'; labels, effects and
    line count stay."""
    msgs = scenario.parse(data, sid)
    first = next(m.first for m in msgs if m.id == mid) if mid else 0
    lines = data.split(b'\r\n')
    dead = {i for m in msgs if m.first < first for i in range(m.first, m.last + 1)}
    for i, line in enumerate(lines):
        body = line.rstrip(b'\r')
        if PROMPT.fullmatch(body) or i < first and (i in dead or WAIT.fullmatch(body)):
            lines[i] = b'w1' + line[len(body):]
    return b'\r\n'.join(lines)


def linear(data: bytes) -> bytes:
    """Every block end 'wc_' becomes 'wc', and every bare '_' but the last 'w1' (same line count), so the text runs
    on through every block: the flow bytecode never takes over mid-script (s112 hung there after a bare '_').
    'inNNN' (prep menu) lines become 'w1' too: taps never leave that menu (s148 stopped there).
    A block that ends on text with no 'wc' (flow clears that box) gets 'wc' instead, or the next text draws over it
    (s146-0833/0984)."""
    lines = data.split(b'\r\n')
    def ends(l):         # ends in a real '_' (not the 0x5F trail byte of a kanji such as 神); labels never end blocks
        b = l.rstrip(b'\r')
        return not b.startswith(b'/') and b.decode('cp932', 'replace').endswith('_')
    last = max((i for i, l in enumerate(lines) if ends(l)), default=-1)   # the script's own end stays
    def unwaited(l):     # a text line (tag or full-width indent) without its own wait
        return l.startswith((b'[', b'\x81\x40')) and not l.rstrip(b'\r_').endswith(b'wc')
    def flat(i, l):
        body = l.rstrip(b'\r')
        tail = l[len(body):]
        if i == last or body.startswith(b'/'):
            return l
        if re.fullmatch(rb'in ?\d+_?', body):
            return b'w1' + tail
        if not ends(l):
            return l
        if body.endswith(b'wc_'):
            return body[:-1] + tail
        if body != b'_' and unwaited(body):                                 # '...だ。_'
            return body[:-1] + b'wc' + tail
        if body == b'_':
            return (b'wc' if i and unwaited(lines[i - 1]) else b'w1') + tail
        return l
    return b'\r\n'.join(flat(i, l) for i, l in enumerate(lines))


def warp(p, sid: str, mid: str | None = None, lin: bool = False):
    n = int(sid.lstrip('s'))
    assert n % 2 == 0, 'text scripts have even ids'
    for k in (0, 1):                # text, then its flow bytecode
        src = pak.entry(p, scenario.SCRIPTS + (n + k,))
        dst = pak.entry(p, scenario.SCRIPTS + (START + k,))
        dst.flag, dst.data = src.flag, src.data
    path = scenario.SCRIPTS + (START,)
    data = skip_to(pak.read(p, path), sid, mid)
    pak.write(p, path, linear(data) if lin else data)


CARDS = [b'ch%d' % n for n in (*range(10000, 10033), 10100)]   # chapter title cards, (1,6,90) (docs/re/graphics.md)


def cards(p):
    """New Game shows every chapter title card in turn: s002's longest run of plain lines (no labels, so the flow
    bytecode still fits) becomes card commands; the lines before it race through as in --at."""
    warp(p, 's002')
    path = scenario.SCRIPTS + (START,)
    data = pak.read(p, path)
    lines = data.split(b'\r\n')
    def run_len(i):
        n = 0
        while i + n < len(lines) and not lines[i + n].startswith((b'/', b'_')):
            n += 1
        return n
    m = max(scenario.parse(data, 's002'), key=lambda m: run_len(m.first))
    show = [b'ef01x+000y+000w+000h+000s1bi1bg1010']   # black background, as before s006's card
    for c in CARDS:
        show += [b'ef01x+000y+000w+000h+000s4ci4' + c, b'w100', b'ef01x+000y+000w+000h+000s3co3']
    assert len(show) <= run_len(m.first), 'run too short for the cards'
    lines = skip_to(data, 's002', m.id).split(b'\r\n')
    lines[m.first:m.first + len(show)] = show
    pak.write(p, path, b'\r\n'.join(lines))


def scene_list(p):
    for _, sid, data in scenario.scripts(p):
        msgs = scenario.parse(data, sid)
        en = (build.ROOT / 'script' / 'en' / f'{sid}.json').exists()
        first = msgs[0].text.split('\n')[0] if msgs else ''
        print(sid, f'{len(msgs):5d} msgs', 'EN' if en else 'ja', msgs[0].speaker if msgs else '', first)


def run(rom: str, name: str, frames: int):
    """Cold boot, tap the title and every text box; shots + contact sheet in work/qa/warp/<name>."""
    out = build.ROOT / 'work' / 'qa' / 'warp' / name
    out.mkdir(parents=True, exist_ok=True)
    route = out / 'route.txt'
    # alternate tap heights: y=93 starts the title and advances text, y=55 hits the top item of floor menus
    route.write_text(f'{3 * TAP} -\n' + f'6 t128,93\n{TAP - 6} -\n6 t128,55\n{TAP - 6} -\n' * (frames // TAP // 2))
    # skill now ships as the translate-retro-game plugin (marketplace checkout auto-updates)
    emu = (Path.home() / '.claude' / 'plugins' / 'marketplaces' / 'retro-translation' / 'skills'
           / 'translate-retro-game' / 'scripts' / 'emu.py')
    subprocess.run([sys.executable, '-X', 'utf8', str(emu), rom, '--out', str(out), '--route', str(route),
                    '--script', str(Path(__file__).with_name('glyphlog.lua')),   # text coverage (textcover_tl.py)
                    '--shot-every', str(TAP), '--sheet', '--timeout', str(max(300, frames // 40))],  # >=40 fps even at -j 6; a hung emulator (s086) dies sooner
                   check=True, cwd=build.ROOT)   # one shot per box, just before its tap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('script', nargs='?', help='text script id, e.g. s004')
    ap.add_argument('--at', help='message id to start at, e.g. s004-0020')
    ap.add_argument('--list', action='store_true', help='list scripts: message count, translated?, first line')
    ap.add_argument('--cards', action='store_true', help='instead of a script: every chapter title card in turn')
    ap.add_argument('--run', type=int, metavar='FRAMES', help='then boot it headless for FRAMES, tapping through')
    ap.add_argument('--markers', action='store_true', help='marker rows in the untranslated tables (tools/markers.py)')
    ap.add_argument('--linear', action='store_true', help="block ends 'wc_' -> 'wc' (text coverage experiment)")
    ap.add_argument('-o', '--out', default=str(build.OUT / 'debug.nds'))
    ap.add_argument('--name', help='shots dir work/qa/warp/NAME (default: the script or --at id)')
    a = ap.parse_args()
    rom, p = build.load()
    if a.list or not (a.script or a.cards):
        return scene_list(p)
    build.patch(p, a.markers)
    build.namehack.patch_arm9(rom)
    build.movies.swap(rom)
    cards(p) if a.cards else warp(p, a.script, a.at, a.linear)
    rom.setFileByName('main.pak', pak.build(p))
    rom.saveToFile(a.out)
    print('wrote', a.out)
    if a.run:
        run(a.out, a.name or ('cards' if a.cards else a.at or a.script), a.run)


if __name__ == '__main__':
    main()
