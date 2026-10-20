# Tokyo Majin Gakuen Kenpuuchou (NDS) English translation

Skill: translate-retro-game (plugin `translate-retro-game@retro-translation`; scripts in ~/.claude/plugins/marketplaces/retro-translation/skills/translate-retro-game/scripts). Read it before ROM, text or QA work.

## Commands (run from repo root; venv has ndspy + Pillow, no pytest)
- Build:    `.venv/Scripts/python -X utf8 tools/build.py` -> out/tmgk-en.nds + out/tmgk-en.xdelta (needs xdelta3 on PATH, scoop)
- Check:    `for t in tests/test_*.py; do .venv/Scripts/python -X utf8 "$t" >/dev/null || exit 1; done && .venv/Scripts/python -X utf8 tools/validate.py` (~17 s; pre-commit hook runs this)
- Validate: `.venv/Scripts/python -X utf8 tools/validate.py` (text/en vs text/ja + glossary: tokens, speakers, unsupported chars, row overflow)
- Extract:  `.venv/Scripts/python -X utf8 tools/scenario.py extract` (writes text/ja, 106 scripts)
- Release:  not built yet; never publish without the user.

## Emulator QA
- Smoke: `python -X utf8 ~/.claude/plugins/marketplaces/retro-translation/skills/translate-retro-game/scripts/emu.py out/tmgk-en.nds --out work/qa/smoke --route-str "300 -;6 a;300 -" --smoke` (DeSmuME QA fork in tools/desmume-qa, headless, picked before stock tools/desmume; both gitignored; fetch with `fetch_emu.py desmume`). Routes: keys `a+start`, touch `t128,96`.
- Warp (debug tool, no save or playthrough): `.venv/Scripts/python -X utf8 tools/debug/warp.py s004 [--at s004-0020] --run 6000` -> out/debug.nds + work/qa/warp/<id>/sheet.png. `--list` lists scripts. New Game plays slot s002/003; warp copies the target pair there and no-ops earlier lines (dialogue, waits, profile prompts `on/or/oa/op/ob`). Flow bytecode still picks branches: a target in an untaken branch shows the next taken one. `--at` can freeze later on a half-drawn yin-yang screen (untranslated control too); a tour without `--at` runs s002 to the Sakuma battle (~110k frames). Never ship debug.nds.
- Review a run: `.venv/Scripts/python -X utf8 tools/debug/boxes.py work/qa/warp/<id>` -> pages of deduped text-box crops labelled by frame.
- Native, not bugs: `※` after the text in later scenes (in the Japanese too). A full last row puts its last cell under the advance cursor.
- Odd-length text pads its last cell with `glyphs.PAD` (U+2002): 6 px advance, no gap around names or before `】`.
- User playtests in melonDS.
- Unwarped, first prologue dialogue comes about 100 s (~6000 frames) in; advance it by touch. Cold-boot after font/code changes.

## Paths
- Original ROM: `rom/*.nds` (gitignored). Output: `out/`. Scratch/savestates: `work/`.
- Text: `text/ja/sNNN.json` (extracted), `text/en/sNNN.json` (id -> English). Font letters: `font/latin.txt`.
- Glossary + style rulings: `glossary.json` (speakers, terms, notes). Spec/plan: `docs/superpowers/specs|plans/2026-10-07-*`.
- Code: `tools/` (pak.py nested PAK, lz11.py, scenario.py, glyphs.py digraphs, font.py NFTR, build.py, debug/warp.py).
- Scenario scripts: PAK (1,10) even = text, odd = flow bytecode; `/N` lines are branch labels (`/12・愛` = emotion choice).

## Rulings
- English target. Claude translates in-session (no API script); the user reviews.
- Anime-fansub style: romaji address terms (nee-chan, onee-san, Senpai, sensei, Transfer-kun); see glossary notes.
- Keep the Japanese flavour: honorifics (-kun/-san/-senpai/-sensei), given name first (Tatsuma Hiyuu), anime romanization (Kyouichi, Daigo). Romanize technique names, with an English gloss where it helps.
- Name tokens `{pm}{pn}{pa}` must match the Japanese. The box is 2 rows (`MAX_ROWS=2`).
- Font: path A (native ASCII) failed because the renderer uses a fixed 12 px pitch. Path B is in use: digraph glyphs, 2 letters per cell.
- Pair codes come from cp932 PUA 0xF040-0xF9FC first. Pairs get no font glyphs (fonts sit in RAM; growing them crashed the game): the find hook in tools/namehack.py draws them into 64 scratch glyphs per text font at run time.
- Don't assume Vietnamese from the username.

## Status
- Done: PAK/LZ11 round-trip, extract, digraph font, s002 prologue fully translated (1526 msgs, validate clean), boot-tested in DeSmuME.
- QA 2026-10-15: s002 toured in DeSmuME (~880 boxes), no overflow. Fixed: tilde glyph. 2026-10-20: location captions horizontal, top left (tools/caption.py; font (1,8,17) upright; max 14 cells).
- Next: user playtests the prologue. Then specs for the remaining 105 scripts, menus, videos, release packaging.- Done 2026-10-21: chapter title cards, save-screen cards, transition screens, opening feng-shui narration (tools/bgtext.py, text/bgtext.json; docs/re/graphics.md). Item cards, 283 (tools/itemcards.py, text/en/items.json). Open fonts in font/ (Liberation Sans Narrow, Anton, TeX Gyre Pagella; licences beside them).
- Done 2026-10-21: encyclopedia (bottom screen, `tools/encyclopedia.py`); needs a fresh-build savestate for QA. A savestate goes stale after any main.pak change (offsets cached); `tools/debug/state_shot.py` shoots from a state (first input must be a touch).
- Done 2026-10-16: English name entry, profile screens, birthplace/birthday, name markers + honorific forms ({pm}, {prNN}); details and remaining checks in docs/re/name-entry.md.
