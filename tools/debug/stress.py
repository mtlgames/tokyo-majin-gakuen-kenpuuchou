"""Stress run: longest player names (12 letters each in surname, given name and nickname) poked into the live
profile every frame (tools/debug/pokes.lua), then the named scenes into work/qa/scenes/<scene>_stress.

    .venv/Scripts/python -X utf8 tools/debug/stress.py [scene ..] [-j 4]   (default: the scenes that show names)
    .venv/Scripts/python -X utf8 tools/debug/stress.py --numbers [scene ..] (every unit's HP/stats = 999; *_max_stress)
    .venv/Scripts/python -X utf8 tools/debug/stress.py --collect         (sheets + manifest only; run ends with it)
    .venv/Scripts/python -X utf8 tools/vqa.py work/qa/stress/manifest.tsv work/qa/stress/verdicts \
        --note "$(.venv/Scripts/python -X utf8 -c 'import sys; sys.path.insert(0,"tools/debug"); import stress; print(stress.NOTE)')"

Names are the widest letters the name screen can type (auto capitals: capital first, then lowercase), as the
pinned name pair codes (font/name_pairs.json) a save holds.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAVE = 0x02188614
FIELDS = {0x33EF: 'Wmwmwmwmwmwm', 0x33FC: 'Mwmwmwmwmwmw', 0x3409: 'Wwwwwwwwwwww'}   # 13-byte reading fields
SCENES = ['save_menu', 'load_menu', 'prep', 'equip', 'story', 'synopsis', 'schedule_menu']


def field(name: str) -> bytes:
    pairs = json.loads((ROOT / 'font' / 'name_pairs.json').read_text('utf-8'))
    assert len(name) <= 12 and len(name) % 2 == 0
    b = b''.join(chr(int(pairs[name[i:i + 2]], 16)).encode('cp932') for i in range(0, len(name), 2))
    return b.ljust(13, b'\0')


def pokes() -> str:
    return ','.join(f'0x{SAVE + off + i:08X}={c}' for off, name in FIELDS.items() for i, c in enumerate(field(name)))


# --numbers: unit records SAVE+0x84, stride 0x70, 38 of them (byte 0 = unit id); +0xC..+0x19 = 7 u16 (HP, stats)
UNITS = range(0x84, 0x1124, 0x70)
NUM_SCENES = ['prep', 'equip', 'equip_list', 'skills', 'battle', 'save_menu']


def number_pokes() -> str:
    return ','.join(f'0x{SAVE + r + 0xC + 2 * i + j:08X}={b}' for r in UNITS for i in range(7)
                    for j, b in enumerate((999).to_bytes(2, 'little')))


def collect():
    """Copy the stress sheets to work/qa/stress/sheets/<scene>-<n>.png and init its qa_gate manifest."""
    sys.path.insert(0, str(ROOT / 'tools'))
    from skill import SKILL
    out = ROOT / 'work/qa/stress/sheets'
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob('*.png'):
        f.unlink()
    for run in sorted((ROOT / 'work/qa/scenes').glob('*_stress')):
        for f in sorted(run.glob('sheet*.png')):
            shutil.copyfile(f, out / f'{run.name}-{f.stem[5:]}.png')
    return subprocess.run([sys.executable, '-X', 'utf8', f'{SKILL}/scripts/qa_gate.py', 'init',
                           str(ROOT / 'work/qa/stress/manifest.tsv'), str(out), '--glob', '*.png']).returncode


NOTE = ('Stress run: the player profile was poked to the longest names the name screen allows (12 letters each): '
        f'surname {FIELDS[0x33EF]}, given name {FIELDS[0x33FC]}, nickname {FIELDS[0x3409]}. Those strings are '
        'deliberate, not garbage. Judge whether every name and the text around it fits its box (no clipping, overlap '
        'or overflow off the box/screen) and that nothing else broke. Early frames before the poke (boot, title) are '
        'normal.')

if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--collect']:
        sys.exit(collect())
    nums = '--numbers' in args
    args = [a for a in args if a != '--numbers']
    if not any(not a.startswith('-') and not a.isdigit() for a in args):
        args = (NUM_SCENES if nums else SCENES) + args
    rc = subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'tools/debug/scenes.py'), *args,
                         '--suffix', '_max_stress' if nums else '_stress', '--script', 'tools/debug/pokes.lua',
                         '--var', f'POKES="{number_pokes() if nums else pokes()}"', '--var', 'POKE_FROM=600'],
                        cwd=ROOT).returncode
    sys.exit(rc or collect())
