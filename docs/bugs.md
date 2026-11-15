# Bugs

Rolling checklist from agent playtests (`docs/playtester-brief.md`). Sessions in `work/playtest/<name>/`; re-check a
session on a new build with `tools/debug/replay.py SESSION --sav work/states/user-2026-10-24.dsv --steps N,..`.

## 2026-10-25 battle prep + prologue battle (user save, ptA party/status, ptB battle, ptC save/load/config)

- [x] ptC 0002 - save/load slot: "Hiyuu Tatsuma啄" stray glyph (label buffer 4 cells, "Tatsuma" filled it; allocator +8 cells)
- [x] ptC 0010 - save/load card ch.1 (bright) still Japanese; kanji header tops showed above the English band
- [x] ptC 0025-0036 - config screen all Japanese (labels, On/Off, play time)
- [x] ptA 0014-0036, ptB 0018-0104 - technique names, furigana, descriptions, map banner and attack ribbon Japanese (skills.py)
- [x] ptA 0017, 0032 - equipment Info card descriptions Japanese; "かし" furigana over the name
- [x] ptA 0014, ptB 0015 - empty slots "なし"; skill info 【属性】/【種別】/マス
- [x] ptB 0010 - map panel "1HiyuuTatsuma"/"1HouraijiKyoui" (now the given name only)
- [x] ptB 0010 - map panel "Range"/"Resist" labels under the icons (tiny 3x5 labels); prep panel 射界/耐性 too
- [x] ptB 0012 - unit list tab 全て (ALL / ALLY / FOE)
- [x] ptB 0032 - "Cncl" buttons (now "Back")
- [x] ptA 0017, ptD 0026 - 強/弱 marks on the Weak chart, battle and prep panels (now +/-)
- [x] ptD, ptE - enemy technique names on the attack ribbon (skills.py "others": (3,2,1-4), 344 names)
- [x] ptD 0092, ptE 0027 - 「%s」を覚えた！！ (now "Learned %s!!", uitext module string with %s)
- [x] ptD 0022, ptE 0008 - enemy panel name blank for Thugs (blank given name was encoded as a pair; kept raw)
- [x] ptD 0016 - Move help wording ("shown at top left of the lower screen")
- [x] ptE 0071 - post-battle scene s004 all Japanese (script/en/s004.json)
- [x] ptE 0070, 0033 - victory and defeat poems (bgtext.json "cells": 2/4/5, 6, 19); verified in the cell, not in game
- [x] ptD 0039 - map panel name: full name as in the Japanese, "given surname" when it fits 86 px, else the given
      name (D12; namehack.panel_name). Seen in game: "1Tatsuma Hiyuu"; the boss panel itself not re-seen (replay
      diverges in the enemy phase)
- [x] ptA 0031 (user shot) - battle prep status: "Houraiji Kyouichi" ran into the Lv mark, surname first. Both
      "%s~%s" builders swapped to given first (namehack); "Kyouichi Houraiji" ends 1 px before Lv (seen in game).
      Two lines don't fit: only the furigana line is free, and its 7x8 kana font has no Latin
- [x] ptB 0012 - unit list: "Kyouichi" ran into the LV column; narrow letters (D11) make it 44 px, a 3 px gap
      before "1" now (still wider than the 36 px name box)
- [x] ptB 0025 - battle help pages: 4bpp tiled screens (2,12,0-6), bgtext.json "maps" (verified in game)
- [x] ptB 0007 - battle intro card 鬪戦之間: tiled screen (2,12,8), "Hall of Battle" (verified in game)
- [x] ptB 0008 - the two flaming banners (place, victory goal): RLE 3D textures (2,15,1-57), tools/banners.py,
      bgtext.json "banners" (stage 1 verified in game, work/qa/ban_B; other 56 checked in work/qa/banprev only)
- [x] 29677ea regression - saved player name "Hiyuu" showed "Hih:u": name-pair codes shifted when new text pairs
      came first; now pinned (font/name_pairs.json, namehack.pin_pairs)
- [x] ptA 0017, ptB 0050 - item name on Info card / drop card started at screen x 0: names lead with a 1 px hair
      space (itemtext.LEAD), verified in game
- [x] ptA 0007 - party popup name chips: "Kyouichi" filled its 49 px chip; 44 px now (narrow letters)
- [x] ptC 0008 - save slot and status panel: surname first; given name first now (D13: conv_hook swaps a marker
      pair in one string, save list labels via slot_first/slot_second), verified in game
- [ ] ptC 0020 - slot saved in a play.py session showed empty in Load (likely harness: backup memory not carried in states)
- [ ] ptB - victory, level-up and results screens not reached yet
