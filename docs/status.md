# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** QA of the prologue slice (s002) while scoping the rest. Last build: fde33e0 (2026-10-21).
- **Done:**
  - PAK/LZ11 round-trip, extract, digraph font, s002 prologue fully translated (1526 msgs, validate clean), boot-tested in DeSmuME.
  - 2026-10-15: s002 toured in DeSmuME (~880 boxes), no overflow. Fixed: tilde glyph.
  - 2026-10-16: English name entry, profile screens, birthplace/birthday, name markers + honorific forms ({pm}, {prNN});
    details and remaining checks in `docs/re/name-entry.md`.
  - 2026-10-20: location captions horizontal, top left (tools/caption.py; font (1,8,17) upright; max 14 cells).
  - 2026-10-21: chapter title cards, save-screen cards, transition screens, opening feng-shui narration
    (tools/bgtext.py, script/bgtext.json; `docs/re/graphics.md`). Item cards, 283 (tools/itemcards.py,
    script/en/items.json). Encyclopedia (bottom screen, tools/encyclopedia.py); needs a fresh-build savestate for QA.
- **Next:** user playtests the prologue. Then specs for the remaining 105 scripts, menus, videos, release packaging.
  The bigger remaining job is text, not graphics. Large text tables outside the scenario scripts are still Japanese:
  - party cards show 京一: character names, readings and nicknames (3,3,*)
  - popups and help text in arm9 (強制参加ユニットです！ and others)
  - encyclopedia, about 360 entries (1,7,*)
  - battle text, 127 KB (2,13,0)
  - chat lines, Old School Building stories, voice captions
- **Still Japanese in graphics** (vertical text or art the tool can't draw): destination signboards; battle victory and
  defeat titles and verses, and the map banners; 射界 / 耐性 and the 強/弱 icons on the status panel; 12 terrain names
  (2-letter slots); logos and CGs.
- **Open bugs:**
  - the turn counter reads "1 Turn"
  - the status panel shows surname first ("Hiyuu Tatsuma")
- **Waiting on the user:**
  - Chapter titles and transition-screen verses (script/bgtext.json) are Claude's translations: review.
  - Item cards (script/en/items.json, 283): review. Unsure: 孔雀/祝福/金剛/羅刹 status names (Peacock, Blessing, Adamant,
    Rasetsu), 伏姫 = Fusehime, 白衣 = Uniform, 足甲 = Greaves, readings guessed for 172 越後呪歌, 182 意美豆怒, 211 大羅仙,
    045 亀次, 048 舎人鬼武; 261 創世記 = Genesis but describes Nostradamus (as in the Japanese). Not yet seen in-game
    (shop/equip screens).
  - Activity chips: the schedule-screen chips only fit 2 letters (Cb / St / Re / Py / Tk). Icons, or leave them Japanese?
  - Quiz grade seals 不可 / 可 / 優: brush calligraphy. Draw a big F / C / A?
  - Names to review: the 37 combo names and the side-story titles (romanized or rendered by agents); the shop tabs fit
    only ~5 letters ("Kyou."); 45 staff-roll names are shortened to an initial plus family name.
  - 方陣技 is "Combo"; it should go into the glossary.
