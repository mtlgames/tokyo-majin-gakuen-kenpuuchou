"""Test patches that isolate a boot failure seen only on real hardware (issue #1).

  hwtest.py BUILD.nds header|data|code    -> build/hwtest/<name>.nds + .xdelta (against the Japanese ROM)

header  the build with the dump's header CRC and size (build.match_dump; for builds made before it, like v1.0)
data    the build's files with the Japanese ARM9 (text may be garbled; logos and title movie should show)
code    the Japanese files with the build's ARM9 (hooks, extra autoload block)
All three get match_dump. Only the boot up to the title screen means anything in data and code. Can run in parallel.
"""
import shutil
import subprocess
import sys
from pathlib import Path

import ndspy.rom

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT / 'tools'))
from build import match_dump, rom_path  # noqa: E402


def make(build: Path, kind: str) -> Path:
    jp = rom_path()
    out = ROOT / 'build' / 'hwtest' / f'{kind}.nds'
    out.parent.mkdir(parents=True, exist_ok=True)
    if kind == 'header':
        shutil.copyfile(build, out)
    else:
        files, code = (build, jp) if kind == 'data' else (jp, build)
        rom, src = (ndspy.rom.NintendoDSRom.fromFile(str(p)) for p in (files, code))
        rom.arm9, rom.arm9PostData = src.arm9, src.arm9PostData
        rom.saveToFile(str(out))
        back = ndspy.rom.NintendoDSRom.fromFile(str(out))
        assert back.arm9 == src.arm9 and back.files == rom.files, 'saved ROM differs from its parts'
    match_dump(out, jp)
    subprocess.run(['xdelta3', '-e', '-9', '-f', '-B', str(jp.stat().st_size), '-A', '-s', str(jp), str(out),
                    str(out.with_suffix('.xdelta'))], check=True)
    return out


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[2] not in ('header', 'data', 'code'):
        raise SystemExit(__doc__)
    print('wrote', make(Path(sys.argv[1]), sys.argv[2]))
