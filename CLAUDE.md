# Tokyo Majin Gakuen Kenpuuchou (NDS) English translation

Skill: translate-retro-game (H:/translation/.claude/skills/translate-retro-game/SKILL.md). Read it before ROM, text or QA work.

## Commands (run from repo root; venv has ndspy + Pillow, no pytest)
- Build:    `.venv/Scripts/python -X utf8 tools/build.py` -> out/tmgk-en.nds + out/tmgk-en.xdelta (needs xdelta3 on PATH, scoop)
- Check:    `for t in tests/test_*.py; do .venv/Scripts/python -X utf8 "$t" >/dev/null || exit 1; done && .venv/Scripts/python -X utf8 tools/validate.py` (~17 s; pre-commit hook runs this)
- Validate: `.venv/Scripts/python -X utf8 tools/validate.py` (text/en vs text/ja + glossary: tokens, speakers, unsupported chars, row overflow)
- Extract:  `.venv/Scripts/python -X utf8 tools/scenario.py extract` (writes text/ja, 106 scripts)
- Release:  not built yet; never publish without the user.

## Emulator QA
- Smoke: `python -X utf8 H:/translation/.claude/skills/translate-retro-game/scripts/emu.py out/tmgk-en.nds --out work/qa/smoke --route-str "300 -;6 a;300 -" --smoke` (DeSmuME + lua51.dll in tools/desmume, gitignored; ~10 s per 600 frames). Routes: keys `a+start`, touch `t128,96`.
- Older `.dsm` movie harness in tools/qa/ (movie.py, dsboot.ps1) is superseded by emu.py; user still playtests in melonDS.
- First prologue dialogue comes about 100 s (~6000 frames) in; advance it by touch. Cold-boot after font/code changes.

## Paths
- Original ROM: `rom/*.nds` (gitignored). Output: `out/`. Scratch/savestates: `work/`.
- Text: `text/ja/sNNN.json` (extracted), `text/en/sNNN.json` (id -> English). Font letters: `font/latin.txt`.
- Glossary + style rulings: `glossary.json` (speakers, terms, notes). Spec/plan: `docs/superpowers/specs|plans/2026-10-07-*`.
- Code: `tools/` (pak.py nested PAK, lz11.py, scenario.py, glyphs.py digraphs, font.py NFTR, build.py).

## Rulings
- English target. Claude translates in-session (no API script); the user reviews.
- Keep the Japanese flavour: honorifics (-kun/-san/-senpai/-sensei), given name first (Tatsuma Hiyuu), anime romanization (Kyouichi, Daigo). Romanize technique names, with an English gloss where it helps.
- Name tokens `{pm}{pn}{pa}` must match the Japanese. The box is 2 rows (`MAX_ROWS=2`).
- Font: path A (native ASCII) failed because the renderer uses a fixed 12 px pitch. Path B is in use: digraph glyphs, 2 letters per cell.
- Pair codes come from cp932 PUA 0xF040-0xF9FC first. The grown dialogue font (2,14,1) is rewritten in the normal PAK layout.
- Don't assume Vietnamese from the username.

## Status
- Done: PAK/LZ11 round-trip, extract, digraph font, s002 prologue fully translated (1526 msgs, validate clean), boot-tested in DeSmuME.
- Next: user playtests the prologue. Then specs for the remaining 105 scripts, menus, videos, release packaging. Open: an odd-length speaker name pads a space before `】`.
