# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase (skill translate-retro-game, mapped 2026-11-15):** slice (s002+s004+battle UI) is in **phase 8 QA**,
  waiting on the user's playtest. The whole game is **phase 6 (translate)** with gaps left in phases 2, 4, 5:
  | # | Phase | State |
  |---|---|---|
  | 1 | Recon | done: docs/re (PAK, LZ11, scenario codes, graphics, name entry) |
  | 2 | Debug tool | done 2026-11-28: warp.py reaches any scenario line and every chapter card (`--cards`); scenes.py + scenes.tsv (43 rows, `--all -j 4`) reach hub menus, shop, equip/skills, encyclopedia, Old School B1 and deep floors, story/battle/post-battle, main ending + staff roll, side-story ending + staff roll + New Game+, Oboro Kitan (gallery, quiz, fortune, settings, music, episode replay); not yet: a populated Biology Lab Load list |
  | 3 | Identity | done: tests/test_pak.py `test_rom_roundtrip`, test_scenario `test_insert_noop_is_identical` |
  | 4 | Extract | scenarios done (106); battle text (2,13,0), encyclopedia (1,7,*), chat/Old School Building/voice captions, equipment descs (0,6,230), arm9 UI strings not extracted |
  | 5 | Marker/width gate | dialogue box measured via s002 tour (2 rows, no overflow); no marker build; other box variants unmeasured |
  | 6 | Translate | 2/106 scripts (s002 1526/1527, s004 100); tables: items, goods, units, popups, skills, ui partly |
  | 7 | Insert/check | check.py green; no `romdiff.py` range check (tools/romdiff.py, tbl.py not copied) |
  | 8 | QA | tours + boxes.py, but no `qa_gate.py` manifest/verdicts, no `textcover.py` run |
  | 9 | Release | not started; no docs/polish.md |
- Skill gaps closed 2026-11-15: pre-commit hook in tools/hooks (core.hooksPath), docs/skill-gotchas.md.
- **Done:**
  - PAK/LZ11 round-trip, extract, digraph font, s002 prologue fully translated (1526 msgs, validate clean), boot-tested in DeSmuME.
  - 2026-10-15: s002 toured in DeSmuME (~880 boxes), no overflow. Fixed: tilde glyph.
  - 2026-10-16: English name entry, profile screens, birthplace/birthday, name markers + honorific forms ({pm}, {prNN});
    details and remaining checks in `docs/re/name-entry.md`.
  - 2026-10-20: location captions horizontal, top left (tools/caption.py; font (1,8,17) upright; max 14 cells).
  - 2026-10-21: chapter title cards, save-screen cards, transition screens, opening feng-shui narration
    (tools/bgtext.py, script/bgtext.json; `docs/re/graphics.md`). Item cards, 283 (tools/itemcards.py,
    script/en/items.json). Encyclopedia (bottom screen, tools/encyclopedia.py); needs a fresh-build savestate for QA.
  - 2026-10-24 (user report: item popup, battle prep): goods cards (1,2), 53 popup pictures incl. the 15 newspapers,
    labels <Ally>/<Enemy> + Power (itemcards.py). Text tables: goods names/descs (3,6,0)+(0,6,229), 122 items
    (tools/itemtext.py, script/en/goods.json, Claude's translation), equipment names (3,4,0) ("short" in items.json
    for 7 long names). Unit names (3,3,0)/(3,3,1), 249 fields + 26 nicknames (tools/charnames.py,
    script/en/units.json): long names are markers that conv_hook expands from the hook blob (ITCM then; main RAM since 2026-11-15). Checked: newspaper popup (warp
    s002-0421), party cards and status panel from the user's save. Name markers are now fixed codes (噐/營):
    before, any new letter pair moved them and old saves showed a blank player name.
    Popups (tools/popups.py, script/en/popups.json): 11 arm9 POPUP00/hint strings + the party-screen
    "<names> must take part." line in menu module (0,4,154,12); its name boxes are 49 px (sprite (0,4,154,10)),
    51 px apart. Checked: entry popup and required-unit warning.
- **Build for the user (2026-11-15 20:11):** build/tmgk-en.nds sha1 847f4365d9168bb0a5b6f79b89f508ffcd4a9171, smoke
  ok. Fixes the crash right after the ending credits (the ending movie overwrote our hook code in ITCM; the blob is
  now its own main-RAM autoload block, heap +0xA000). Cold boot: every savestate in work/states/ is stale (arm9
  layout changed); in-game saves are fine.
- **Oboro Kitan vs PS1 (2026-11-28):** s142-s208 match the PS1 disc's translated S27-S36 (sister repo) bar NDS
  copy edits and a few cut scenes; map and differences in docs/re/oboro-psx.md. Reuse its English when translating them.
- **Next:** user playtests the prologue. Meanwhile, in order: (2) finish phase 2: `tools/debug/scenes.py` (41 rows,
  `--all -j 4`, ~1 h; re-run odd tiles alone, parallel runs are not fully deterministic) reaches everything in the
  phase table above. Done 2026-11-28: all 34 chapter cards (`warp.py --cards`), New Game+ (step 236 -> 6, checked),
  Old School deep floors (`oldschool_deep`: SAVE+8 = floor, poke.lua + WIN_ALL), Kitan episode replay
  (`oboro_episode` = step 219). Only gap: a populated Biology Lab Load list (needs a save made inside a Kitan
  replay; same slot screen as `load_menu`); see docs/re/debug-tool.md. Newly seen Japanese: the side-story
  opening staff names (vertical, over art); the Old School milestone menu is already English. Fixed 2026-11-15: Oboro character gallery
  (`oboro_gallery`) names ran into each other; now "given surname" or the given name alone (namehack
  `gallery_name`, D12); Alan Kuroudo / Marie Claire were reversed. The mark after "Sayaka" is the stage photo
  (lavender pixels, not the text palette; さやか covers it). Kitan grid "Blood/line" does not overlap ("Blood-" is 33 px, slot 32). Still Japanese, found this way:
  the schedule screen, the synopsis (vertical text over art), the Old School dialog 旧校舎 / 地下□階, the side-story staff roll (vertical names over art), the 朧綺譚 logo, the yin-yang choice words
  観る/戻る/問題/占う/設定/聴く/桜之杜; (3) phase 4: extract the
  tables below with roundtrip tests; (4) phase 5: measure every remaining box variant; (5) phase 6: translate the
  remaining 104 scripts in batches with translator agents; (6) phase 8: qa_gate manifest over slice tours.
  The bigger remaining job is text, not graphics. Large text tables outside the scenario scripts are still Japanese:
  - other arm9 UI strings in 0x0216xxxx-0x0217xxxx. Shop tabs 装備/道具 (0x02173E88/90) are font text drawn
    into a sprite canvas, not art: now English via ui.json (scene `shop` 2026-11-15); 全員 (0x02173F04) -> "All",
    screen not seen yet
  - encyclopedia, about 360 entries (1,7,*)
  - battle text, 127 KB (2,13,0)
  - chat lines, Old School Building stories, voice captions
- **Still Japanese in graphics** (vertical text or art the tool can't draw): destination signboards; 12 terrain names
  (2-letter slots); logos and CGs.
  Done 2026-10-25: victory/defeat verses (bgtext.json "cells"), 射界 / 耐性 / 強弱 marks, battle help pages and the
  battle intro card (bgtext.json "maps", tiled screens (2,12,*)), the 57 flaming battle-start banners
  (tools/banners.py, bgtext.json "banners"; only stage 1 seen in game).
- **Typed-name pair codes are pinned** (font/name_pairs.json): saves hold names as pair codes, so never regenerate
  that file; new text pairs take other codes.
- **Battle prep + prologue battle playtest 2026-10-25:** checklist in docs/bugs.md (techniques incl. enemy ones,
  equipment texts, config, save cards, s004 post-battle scene). s004 English is Claude's: review.
- **Open bugs:**
  - the turn counter reads "1 Turn"
  - status panel: fixed by namehack `panel_name` ("Tatsuma Hiyuu", long names given alone; `prep` 2026-11-15).
    Party cards fixed 2026-10-24: name texts 8 px left (popups.py), second name column moved to 9
    (namehack.CARD_FMT); an expanded marker no longer pushes the next card's name onto its Lv icon (conv_hook).
    Names over 8 letters still reach the Lv icon.
  - pair codes stored in saves (birthplace name at SAVE+0x3416) still move when scenario text adds pairs earlier on
- **Waiting on the user:**
  - Chapter titles and transition-screen verses (script/bgtext.json) are Claude's translations: review.
  - Item cards (script/en/items.json, 283): review. Unsure: 孔雀/祝福/金剛/羅刹 status names (Peacock, Blessing, Adamant,
    Rasetsu), 伏姫 = Fusehime, 白衣 = Uniform, 足甲 = Greaves, readings guessed for 172 越後呪歌, 182 意美豆怒, 211 大羅仙,
    045 亀次, 048 舎人鬼武; 261 創世記 = Genesis but describes Nostradamus (as in the Japanese). Shop/equip screens
    are now reachable (scenes `shop`, `equip`): check them there.
  - Activity chips: the schedule-screen chips only fit 2 letters (Cb / St / Re / Py / Tk). Icons, or leave them Japanese?
  - Quiz grade seals 不可 / 可 / 優: brush calligraphy. Draw a big F / C / A?
  - Names to review: the 37 combo names and the side-story titles (romanized or rendered by agents); the shop tabs fit
    only ~5 letters ("Kyou."); 45 staff-roll names are shortened to an initial plus family name.
  - 方陣技 is "Combo"; it should go into the glossary.
  - Goods (script/en/goods.json) and unit names (script/en/units.json, incl. enemies and youkai): review. Unsure:
    劉弦月 = Ryuu Shenyue (from the ｼｪﾝﾕｴ reading), 渦王須 = Kaosu, 鳧蹊 = Fukei, 馬絆 = Bahan, newspaper headlines.
