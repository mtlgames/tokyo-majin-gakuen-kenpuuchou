# Tokyo Majin Gakuen Kenpuuchou (NDS) English translation

Skill: translate-retro-game (Claude Code: plugin, enabled in .claude/settings.json; other agents: `<SKILL_DIR>/SKILL.md`; `$SKILL` = the directory holding its SKILL.md, for the plugin `~/.claude/plugins/marketplaces/retro-translation/skills/translate-retro-game`). Read it before ROM, text or QA work.

## Commands (run from repo root; venv has ndspy + Pillow + keystone, no pytest)
- Build:    `.venv/Scripts/python -X utf8 tools/build.py` -> build/tmgk-en.nds + build/tmgk-en.xdelta (checks the dump against `rom.sha1` first, ends with tools/romcheck.py range check; needs xdelta3 on PATH, scoop)
- Check:    `.venv/Scripts/python -X utf8 tools/check.py` (tests + validate, ~17 s; the pre-commit hook tools/hooks/pre-commit runs this; after cloning: `git config core.hooksPath tools/hooks`). Gotchas for the skill: `docs/skill-gotchas.md`
- Validate: `.venv/Scripts/python -X utf8 tools/validate.py` (script/en vs script/ja + glossary: tokens, speakers, unsupported chars, row overflow)
- Extract:  `.venv/Scripts/python -X utf8 tools/scenario.py extract` (writes script/ja, 106 scripts)
- Smoke:    `python -X utf8 $SKILL/scripts/emu.py build/tmgk-en.nds --out work/qa/smoke --route-str "300 -;6 a;300 -" --smoke` (DeSmuME QA fork in tools/desmume-qa, headless, picked before stock tools/desmume; both gitignored; fetch with `fetch_emu.py desmume`). Routes: keys `a+start`, touch `t128,96`.
- Warp:     `.venv/Scripts/python -X utf8 tools/debug/warp.py s004 [--at s004-0020] --run 6000` -> build/debug.nds + work/qa/warp/<id>/sheet.png (debug tool, no save or playthrough; never ask the user to play to a scene). `--list` lists scripts; `--cards --run 9000` shows all 34 chapter title cards in turn. New Game plays slot s002/003; warp copies the target pair there and no-ops earlier lines (dialogue, waits, profile prompts `on/or/oa/op/ob`). Flow bytecode still picks branches: a target in an untaken branch shows the next taken one. `--at` can freeze later on a half-drawn yin-yang screen (untranslated control too); a tour without `--at` runs s002 to the Sakuma battle (~110k frames). Never ship debug.nds.
- Scenes:   `.venv/Scripts/python -X utf8 tools/debug/scenes.py --list | NAME.. | --all -j 4 | --step N [--route R]` -> work/qa/scenes/<name>/ (menus, endings, credits, Oboro Kitan by story step; list in tools/debug/scenes.tsv, notes docs/re/debug-tool.md). `--orig` runs the same on an untranslated ROM: our bug or the game's? `--markers` = marker build (tools/markers.py; widths in docs/boxes.tsv).
- Review a run: `.venv/Scripts/python -X utf8 tools/debug/boxes.py work/qa/warp/<id>` -> pages of deduped text-box crops labelled by frame.
- Release:  `tools/release.py --version X.Y` (v1.0-v1.2 are GitHub releases); never publish without the user. The next build needs a new screen tour: D50 waives it for the v1.2 ROM only.
- Movies:   `.venv/Scripts/python -X utf8 tools/movies.py make|sheet [NAME]` (credits in the Mobiclip movies, script/movies.json; needs tools/mobipeg/ffmpeg.exe + ffprobe.exe from github.com/quatric/mobipeg; build refuses a stale movie). The sound is the original's, byte for byte; romcheck fails the build otherwise. Notes: `docs/re/movies.md`
- Clean:    `python -X utf8 tools/clean.py` (published projects: lists rebuildable/downloadable files; `--yes` deletes)

## Paths
- Original ROM: `rom/Tokyo Majin Gakuen - Kenpuuchou (Japan).nds` (gitignored; SHA-1 in `rom.sha1`, checked by `tools/check_rom.py`). Output: `build/`. Scratch/savestates: `work/`.
- Text: `script/ja/sNNN.json` (extracted), `script/en/sNNN.json` (id -> English); `script/en/items.json`, `encyclopedia.json`; `script/bgtext.json` (picture text), `script/sysmsg_en.txt`. Graphics jobs: `gfx/`. Font letters: `font/latin.txt`.
- Glossary + style rulings: `glossary.md` (rulings, speakers, terms; build.py and validate.py read its Speakers table). Decisions: `docs/decisions.md`. RE notes index: `docs/re/README.md`. Fonts and their licences: `docs/fonts.md`. Spec/plan: `docs/superpowers/specs|plans/2026-10-07-*`.
- Code: `tools/` (pak.py nested PAK, lz11.py, scenario.py, glyphs.py digraphs, font.py NFTR, build.py, debug/warp.py).
- Scenario scripts: PAK (1,10) even = text, odd = flow bytecode; `/N` lines are branch labels (`/12・愛` = emotion choice). Choice words sit in the flow leaves (tools/choicetext.py -> script/ja/choices.json).

## Rulings
- Edit source files (.py .lua .asm .tbl .json) only with the file-edit tool; scripts here read and analyse, never `.replace()` and write back.
- The user's decisions, with the options and reasons: `docs/decisions.md`. Read it before asking the user anything; add each new ruling there the same session.
- Player bug reports: GitHub issues (`gh issue list --label bug`). Copy the attached save into `work/states/`, reproduce in the emulator, fix, commit with `Fixes #N`, and update `docs/status.md`.
- Name tokens `{pm}{pn}{pa}` must match the Japanese. The box is 2 rows (`MAX_ROWS=2`).
- Pair codes come from cp932 PUA 0xF040-0xF9FC first (glyphs.POOL minus font codes, ~2400), then `glyphs.SPARE`: ~1800 level-2 kanji the fonts have but no Japanese text uses (build.spare_codes; the find hook checks pairs before the font; tested in game 2026-11-29 with `scenes.py --spare-first`). Pairs get no font glyphs (fonts sit in RAM; growing them crashed the game): the find hook in tools/namehack.py draws them into 64 scratch glyphs per text font at run time.
- Native, not bugs: `※` after the text in later scenes (in the Japanese too). A full last row puts its last cell under the advance cursor.
- Odd-length text pads its last cell with `glyphs.PAD` (U+2002): 6 px advance, no gap around names or before `】`.
- User playtests in melonDS. Unwarped, first prologue dialogue comes about 100 s (~6000 frames) in; advance it by touch. Cold-boot after font/code changes.
- A savestate goes stale after any main.pak change (offsets cached); `tools/debug/state_shot.py` shoots from a state (first input must be a touch).
- Don't assume Vietnamese from the username.

## Status
`docs/status.md`: done, next, open bugs. Update it at the end of every session.
