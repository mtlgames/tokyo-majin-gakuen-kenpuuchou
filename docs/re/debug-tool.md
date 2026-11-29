# Debug tool (phase 2): how to reach any scene

Goal (skill emulator-qa.md §Debug tool): `tools/debug/` reaches every chapter, menu, shop, battle type, minigame,
ending and the credits from a cold boot, each with a shot.

## What works now
- `tools/debug/warp.py sNNN [--at id]`: copies a scenario text/flow pair into New Game's slot (s002/003). Reaches
  any dialogue line. Skips the chapter card (chapter entry isn't the game's own) and doesn't reach menus.
- Savestates in `work/states/` (battle_prep, s002_battle, s002_party...) and the user save `user-2026-10-24.dsv`
  (battle prep after s002): go stale after main.pak changes.

## Findings 2026-11-15
- **guess→checked:** no leftover debug menu. arm9 holds only `-- DEBUG WINDOWS DISP --` / `OFF WIN(%2d)` (0x0216F6FC),
  a window-layer toggle, not a scene select.
- **verified (scan of all 106 text scripts):** text scripts never start battles, menus or shops. Their commands are
  display/sound only: ef, w, si, xa, mi, mo, wge, fi, so, in, bgo, ig, eg, fq, ws, fs, mq, ms, wc, c, gc, g, profile
  prompts on/or/oa/op/ob, a, l, r, s. So the chapter sequence (script → battle → script → prep) lives in code or in
  a table outside PAK (1,10).
- **guess:** small ascending u16 tables (0,12,14) `1,3,6,8,10,13,15,...` and (0,0,0,2,2) `2,4,7,10,12,14,...` may be
  per-chapter indices. Not tested.
- PAK (4,0) is a 9 KB LZ11 code module tagged `CN1_ScriptSMAPI`; not read yet.
- Save struct 0x02188614 (name-entry.md); serializer 0x0205E538, loader 0x0205EB5C. Story progress is almost
  certainly in it.

## Story step (found 2026-11-15, verified)
- **SAVE+4** (u8) = scenario mode; 0-2 use the step at **SAVE+6** (u16), 3-5 use SAVE+8 (other scenario set,
  `majin_oboro.mods`?). Readers 0x0205CBC0 (get), 0x0205CC00 (increment: +6 wraps 0xED → 6; +8 skips 3, 0xD,
  0x1A...). Found by RAM diff mid-s002 (1) vs battle prep (2); writers 0x0205C830 (New Game reset, ~f999),
  0x0205E9D8 (save load).
- **Step table** arm9 0x0216753E, 0xED u8 pairs (type, chapter), read by 0x0205D284 (`[0x0216753F + step*2]`).
  Per chapter mostly 7,3,1,4,2,1,4,2,1. First step of each type: 0:0 1:2 4:3 2:4 6:6 3:7 7:15 9:108 8:198 5:199
  14:219. Chapters 1-28; step 218 is (1,0).
- **Warp:** `tools/debug/step.lua` holds SAVE+6 >= STEP from frame FROM (1300, after the New Game reset) while
  s004 runs from its last line; when it ends the game starts STEP+1. `tools/debug/scenes.py` wraps this,
  `scenes.tsv` is the list. Writing it at boot (before the reset) gives a black screen.
- Seen (work/qa/scenes/stepNNN): types 6/7/9 → schedule screen; type 1 (step 17) → battle prep; type 8 → desk +
  "Clear Story" save; types 5/14 and step 236 → compass narration; step 218 → "Save game data and quit?".
- Jumping straight to types 2, 3, 4 (steps 16, 18, 19) goes black from ~f2100 and stays black. **Fixed by
  going through the menu (verified):** schedule (15) → Back → Continue (tap twice, then A) starts step 16 = type 3,
  a story script (ch3, Japanese, advance by touch); prep (17) → Back → Battle (tap twice, then A) starts step 18 =
  type 4, the battle ("Hall of Battle" card). scenes.tsv column 4 holds these routes (`story`, `battle`,
  `schedule_menu`, `prep_menu`). So type 3 = story script, 4 = battle, 2 = post-battle script (guess).
- **Battle win (verified 2026-11-15): `tools/debug/win.lua`.** Battle object 0x021C822C (ch3 and ch28 battles):
  [obj+4] = battle scene from the handler table 0x02168004 (dispatch 0x020B4154), [obj+8] = sub-phase from table
  0x02168064 (dispatch 0x020B564C): 0/1 setup, 2 = battle (handler 0x020B84C0), 3 = victory ("Katidoki" verse),
  4 = defeat ("Yomikuni"). The battle handler reads the result word [[obj+0x58]+0x32C4] (0 going on, 1 won, 2 lost)
  and switches phase with its cleanup; win.lua sets it to 1. Writing 3 to [obj+8] directly froze the emulator after
  the victory screen. After the win the game starts the next step: step 19 = type 2 = post-battle script. So types:
  3 story script, 4 battle, 2 post-battle script, 1 prep. scenes.tsv column 5 = frame from which win.lua acts
  (`after_battle`, `final_battle`).
- Battle units (unused now): 0x110-byte records from 0x022ABF6E (byte +1 = unit id: player 0x01, enemies 0x80+;
  +14/+16 = HP cur/max u16). Zeroing enemy HP does not end the battle.
- **Tooling gotchas:** exec hooks (L.on_exec) miss most addresses without `emu.py --debugger`, and `--debugger` runs
  about 30x slower; prefer frame hooks on RAM. probes/watch.lua logs one line per PC, which hides the other units a
  loop reads.
- Step order is not script order: step 235 (ch28 post-battle) opens with Sakuma's "クッ…", which looks like s156
  (judged by its first line). Endings and credits are not reached yet: what starts the staff roll (graphics
  000/016/003) is unknown; the route ran out after step 235's script.
- Holding SAVE+6 at another value while on the hub only relabels the hub (step 18 at the schedule hub shows the prep
  hub): the hub reads the step type live. Prep → Battle at step 18 starts the step-19 battle (another map).
- **Hub (verified 2026-11-15, scenes.tsv):** schedule hub = Schedule / Synopsis / Detour / Save / Load / Config /
  Continue; prep hub = Party / Synopsis / Save / Load / Config / Battle. Menu items: tap twice; Continue/Battle also
  need A. Detour = 3 signboards: newspaper club (Read Paper → No. 1-15), Kisaragi Shop (Buy/Sell), Old School
  Building (dialog 旧校舎 ◀ 地下□階 / History ▶, A confirms; floor → Yes → party pick with Descend).
- **Party screens (verified 2026-11-15, cold boot):** the unit card takes A, not touch. Old School pick: tap the
  info dialog away, A (cursor on), A (card pink = picked), B (leave the list), tap Descend twice, A, A → "Hall of
  Battle" → dungeon battle (`oldschool`). Prep: Status tab twice, A, A → Equip screen (3 slots, Equip/Skills/Back);
  Y = item info (picture + English description), A on a slot = owned list; B then Skills tab twice = skill list
  (`equip`, `equip_list`, `skills`). Tabs ignore taps while a list has focus: B first.
- **Ending + credits (verified 2026-11-15, cold boot):** after `final_battle`, keep tapping through step 235's script
  (~f27000): ending movie, then the staff roll (~f31500-36000), then the 東京魔人學園剣風帖 logo. About f37500,
  then (as the untranslated ROM) a schedule screen (`after_credits`). Until 2026-11-15 the translated build crashed
  right after the logo: the movie overwrote our hook code in ITCM (name-entry.md, "Hook code space"); found by
  `scenes.py --orig` (same route on a warp-only untranslated ROM) and `tools/debug/itcm_dump.lua`. step.lua lets go
  once the step has passed STEP. scenes.tsv routes take `@row;` (another row's route first) and `a|b*N` (steps a;b
  N times); `--step N --route R --win F --name X` runs one ad-hoc warp.
- **Two staff rolls (verified 2026-11-15):** the main story ends in ch23: prep 194 → battle 195 → ending script
  196 (shrine, sunrise, party art) → step 197 (table says type 1) plays the main staff roll (horizontal, English) →
  198 desk + "Clear Story" save (`main_ending`, `main_credits`). Steps 199-236 (ch24-28) are the side stories
  (save card "Side Story 1 / Secret Sword"); their finale 233-235 ends in the movie + vertical Japanese staff roll
  (`ending`, `credits`), then New Game+: **verified 2026-11-28**, step 236 → 6 at ~f37500 (step.lua now logs every
  step change after it lets go) and the ch2 schedule screen opens (`after_credits`).
- **Chapter title cards (verified 2026-11-28):** `ch100NN` commands near the top of each chapter's first script
  (s006 = ch2 ... s178; ch1 = ch10100 in s002/s154). `warp.py --cards --run 9000` turns s002's longest label-free
  run of lines into a slideshow of all 34 (ch10000-ch10032 + ch10100, w100 each), done by ~f8500.
- **Old School floors (verified 2026-11-28):** after a won floor battle the game goes on to the next floor at once;
  every few floors it shows a milestone menu over the building (money/EXP x1.25 at B8, Stat/Equip / Descend /
  Escape; taps at y96 hit Descend) and sometimes a "Descend?" Yes/No. SAVE+8 (0x0218861C, the side-story step in
  modes 3-5) is the floor of the current run in mode 0: 1 at the party pick, +1 per floor (~1600 frames each with
  `WIN_ALL`). The 旧校舎 dialog still offers B1 when SAVE+8 is poked at the hub (it is reset on entry); poked to
  19 at the party pick, the next floor pays x1.75 and bigger bonuses (`oldschool_deep`: tools/debug/poke.lua +
  win.lua `WIN_ALL=1`). scenes.tsv column 6 holds such extra emu.py args.
- **Kitan episode replay (verified 2026-11-28):** episode grid → Bloodline sets story step 219 (ch27 start, type 14)
  with mode SAVE+4 still 0: vertical opening staff names, compass narration, date card, Asuka school
  (`oboro_episode`). Biology Lab Load wants a save made inside such a replay ("No ... Oboro Kitan side story data"
  is one of three such warnings, gfx/e_popups.json); not reached. Tried: saving at the clear desk with SAVE+4
  forced to 3 sent the game to the Old School milestone menu instead (SAVE+8 doubles as the floor).
  Tried 2026-11-28: the replay runs step 219 (f6581) then 220 (f11235, type 6) = s146 as an adventure, not a hub:
  choice 生物室へ移動する / まだ、教室に残る (text in flow s147, rows at bottom y56/y76), then name + nickname
  entry ("Is this OK?" Left+A). Poking SAVE+6 to 220 during 219 starts 221 (type 1, prep hub with Save) but the
  emulator hangs right there. No-op'ing s146-s152 messages in place (warp.skip_to) gets past the choices and names
  but then freezes on the half-drawn yin-yang over a red flash, as `warp.py --at` does. A real save needs the
  replay played through s146 by hand (thousands of frames, choices); not worth it: the Load list is load_menu's
  slot screen.
- **Oboro Kitan (verified 2026-11-15):** at step 198 (Clear Story desk) B, B, End, Yes (Left+A) goes straight into
  Oboro Kitan's Biology Lab (Inugami: Kitan / Load / Back); Back → 朧綺譚 logo + school map. (A soft reset after step
  198 also shows Delete Data + Oboro Kitan on the title, but DeSmuME hung after the reset in about 1 run in 3, so
  the rows avoid it.) Each place is a character with yin-yang choices (Japanese graphics): Auditorium 観る =
  character gallery, Old School 問題 = Komaki's quiz (Part 1 / Part 2 / Overall menu, questions s204-s210), Occult
  Club 占う = fortune sticks, Staff Room 設定 = settings, (x50,y135) 聴く = music player, 3-C 桜之杜 (greyed),
  Biology Lab Kitan = load slot → episode grid (kanji, English titles where unlocked; Dragon's Hour replays the
  ending movie), Load = "No ... side story data found!". arm9 names: obo_ok_cha/gra/ep, obo_k_quiz + grade seals
  obo_k_huka/ka/yuu. Rows `oboro_*`. Yin-yang choices: first tap highlights, A (or a second tap) confirms.
  Episode grid → Bloodline (t148,52 twice, A) replays the side story (title card, date card, Japanese script).
- **SAVE+4 = 3-5 (read 2026-11-15, arm9):** increment 0x0205CC00 for modes 3/4 skips SAVE+8 = 3, 0xD, 0x1A ...
  0x82 (13-step blocks, 11 episodes = the Oboro Kitan side-story set); mode 5 skips them only if bit n of
  SAVE+0x3462 is set (episode unlocked). The step-type reader 0x0205D284 returns 0 for modes 3-5, so another flow
  runs them. `scenes.py --step 1 --mode 3` (step.lua MODE) goes black after s004, as direct jumps to story types do;
  needs the data the Biology Lab Load reads. Their scripts are still reachable with warp.py, so not pursued.
  Emu.py `--var`s are Lua globals shared by every script: step.lua reads MODE, so other scripts need other names.
- **`--all -j 4` (2026-11-15):** 39/40 rows right on the first full run, ~1 h. Under parallel load DeSmuME runs are
  not fully deterministic: one run never drew a frame (`detour`, timeout) and one diverged (`oldschool` ended in
  the shop). Both were right when re-run alone, so re-run odd tiles alone before trusting or fixing them. Final
  shots: work/qa/scenes/_all/sheet*.png.
- **Heap moved:** the translated arm9 starts the heap 0xA000 later, so heap addresses here (battle object
  0x021C822C, unit records 0x022ABF6E) are +0xA000 in debug.nds; win.lua adds it, `--orig` passes the original.
- **Encyclopedia (verified):** in any story dialogue, tap the cloud icon right of the yin-yang (bottom t205,45)
  twice: kana tabs + English index (`encyclopedia`).

## Screens (found 2026-11-29, verified by shots)
- arm9 0x02009B6C-0x02009CC8: 44 (key hash, factory) pairs, registered at boot (0x02058CC8) into the screen
  manager 0x0218807C+0x2C4; 0x02058BA4 looks a key up and calls its factory. The factory builds a small
  descriptor; its vtable's first method builds the real screen. Names are only hashes (CRC32/FNV/djb2 etc. of the
  arm9 strings don't match).
- PAK (4,0) `CN1_ScriptSMAPI` (code, 9 KB): its boot code registers each screen (key, id) and fills per-screen
  slot tables (slot -> next screen id), e.g. the step controller (key 0x414BF37B, factory 0x0205C450) slot 0x31
  and the battle screen (0x689010B1, 0x020B3DA8) slot 0x0E -> id 0x16F54F4C = key 0x71F449A1 (factory 0x0212A714).
- 0x0212A714 = the **Oboro Kitan Old School place** (Daigo; greeting rows arm9 0x02176D88; yin-yang 旧校舎 /
  真旧校舎 / 螺旋洞 / 戻る). Screen class vtable 0x02176E80, built by 0x0212AEB0, which loads the Old School
  cards (0,17,96) and briefs (0,17,97), 50 each (0x0212C3F0, by PAK hash). 螺旋洞 (Spiral Cave) = mission list
  第N問 (bottom), card + "Victory Conditions" (top), brief (middle panel). Not on the Kitan map at our warp's
  progress (unlock unknown). Reach it: `scenes.py --markers --swap 9270c54e=0212a714 spiral_cave` (0x9270C54E =
  the Occult club place, factory 0x0212A8F0). Outside the Kitan (no clear save) it warns "No ... scenario data
  found" and 螺旋洞 hangs.
- Tools: `scenes.py --swap KEY=FACTORY` (make_rom patches the registry); tools/debug/vtscan.lua (is a class
  instance in RAM? scan for its vtable); tools/debug/screenlog.lua (log 0x020592E0 calls: all 45 registrations at f7).

## Party roster and arm9 string usage (2026-11-29)
- Character records: 0x02188628 + i*0xE0 (i = units.json order: 0 Hiyuu, 1 Kyouichi, ...; byte +0 = 2i). Byte
  **+0x50 = 1 puts the character on the roster** (Old School pick lists them; found by bisecting a RAM diff of the
  user save vs a warp, work/bisect.py). Poke from ~f2000: `--script tools/debug/pokes.lua --var POKES="0x2188728=1,..."`
  (many bytes, every frame). Story battles keep their fixed party. With Kyouichi + Daigo (combo 11) in an
  Old School battle the unit menu has no Combo entry: the formation and the "condition learned" flag (popup
  方陣技 No.N …会得) are still unknown.
- **Battle unit menu** = PAK (2,9,5,54) `CN1_MajinMenuScriptAPI`, PIC code loaded at 0x02198910 when the menu
  opens (other modules use that address earlier). Exec hooks there need `emu.py --debugger` (JIT skips them;
  an Old School battle run takes ~80 s interpreted). Entry reads script args: arg0 (0x50), arg1 = **button mask**
  (9 bits, one button per set bit, read into r0 at 0x0219896C; Kyouichi got 0x1DA). Bit 0x20 = **Combo**:
  `--script tools/debug/orreg.lua --var OR_AT=0x0219896C --var OR_VAL=0x20 --var OR_FROM=10000` shows it;
  choosing it opens an empty combo-name box ("*") and "Choose where to use it.". The mask comes from the battle
  script, so the real check is upstream. Button graphics are named kodo_*_n/_r (hojin = 方陣), loaded via
  sprintf "%s.NCGR" (0x02003954; tools/debug/sprintf.lua logs names).
- Combo leads (arm9 strings): `HojinAtk Prc Start!!` 0x02171E18 used by the combo attack process 0x02088F80
  (battle object in sl; member count at +0x22E); `houjin.bin` 0x02172F88 = a section that 0x020B1940 reads from
  container hash 0xAFA06512 = PAK (3,1) (14 KB save template) into 0x24-byte records (obj+0x20, count obj+0x24);
  not called on New Game warp nor on Continue of the user save (data link / NG+ import?). `MenuHoujin` module
  (2,9,3,110) = the combo picker; `HoujinFace%02d`, (0,8,4,99) houjin_* sprites (status-screen combo tab).
  With bit 0x20 forced the picker is empty: the per-unit combo list is computed upstream.
- **The combo menu check** (found 2026-11-29): unit command menu 0x02083B54 (r10 = battle object), state 2:
  `bl 0x0208953C` fills a 38-bit set of usable combos at [r10+0xD0]; any bit set -> 0x020C1D0C(moved?, hasCombo)
  returns the button mask with 0x20; 0x020AA2F4 -> 0x020AA0D0 -> start_task 0x02053E4C(0x02187EE8, module, 3,
  0x50, mask, 0) runs the menu module. Call chain found with tools/debug/regs.lua (`--debugger`: the JIT also
  skips arm9 exec hooks). `tools/debug/combo.lua --var COMBO_BIT=N` sets bit N after the check: Combo shows,
  the picker lists combo N (bit 10 = "Onmyou Reifujin"), then "Choose where to use it."; with Kyouichi alone
  (Daigo not on the field: only Hiyuu + Kyouichi were deployed in the Old School B1 run) no cell confirms, so
  target cells come from the member formation too. Next: deploy both members (or find the target check in
  0x0208953C / the attack process 0x02088F80) to play the cut-in.
- **Combo formation rule** (static read of 0x0208953C, 2026-11-29): for each of the 8 cells around the actor
  (centre at battle+4 -> +0x32D0/+0x32D2) whose occupant is an enemy (0x02089D74: cell slot 1..11 = ally (1),
  12..31 = enemy (2); slot from 0x02080C80(obj, x, y, 0)), 0x020895D4 checks the enemy's 4 orthogonal neighbours
  for allies with char index (+0x50) <= 0x1A, state 0x0E (0x02073458) and not the actor's own side id
  (0x02092DB8): count r4, mask r5 |= 1 << (char-1). Then it walks the combo table [r6+0x20], count [r6+0x24],
  0x24-byte records (rec+0x18 = partner count, +0x1C/+0x20 member masks) and ORs matches into [battle+0xD0].
  So: actor next to an enemy (diagonal ok), partner orthogonally next to the same enemy, and the combo in the
  table (filled by 0x020B1940 from houjin.bin, which our warps never call: maybe empty there).
  Runtime (tools/debug/hojinlog.lua, `--debugger`): the table is full in the Old School run (38 records, rec+1 =
  combo id, mask bit = char id - 1 in canon order: 0 Hiyuu, 1 Kyouichi, 3 Daigo, 5 Umon). Combo 11 Sahasrara =
  0x0B (Hiyuu + Kyouichi + Daigo). Grid = [battle+4]+0xB5A + y*35 + x (slot; 0x20/0x21 = walls);
  tools/debug/griddump.lua prints it. **Cut-in reached 2026-11-29**: work/os_pick4_route.txt (oldschool route,
  pick Hiyuu (extra A), Kyouichi, Umon, Daigo; slots 01-04 = Hiyuu, Kyouichi, Daigo, Umon) -> state
  work/states/os_pick4.dst (Hiyuu's menu, battle 0x023093FC); then
  `--script tools/debug/gridpoke.lua --var GRIDPOKES="11,8=02;13,8=03" --var BATTLE=0x023093FC` (partners
  round the enemy at (12,8)) and route `6 t126,135;60 -;6 t126,135;120 -;6 a;150 -;6 t126,79;60 -;6 t126,79;200 -;6 a;200 -;6 a;200 -;6 a;200 -;6 a;200 -`
  (Cancel, reopen, Combo, A on Sahasrara, A on the target) plays the cut-in (~f1100-1700; docs/boxes/combo.png).
- **arm9 leftovers, static (2026-11-29):** chapter names 0x021781D8.. come only from getter switch 0x021465F0
  (index 0..0x17), called once, from MenuGraph's redraw 0x02145CE4 (vtable 0x0217816C, name 0x02178158 "MenuGraph",
  `%3d` + name, `－－－` when empty). Its input method 0x02145BE0: left/right step the chapter (+0x40, 1..+0x41),
  up/down a 5-row cursor (+0x42). Built once, at 0x020FB9E4 inside screen factory 0x020F4644 (key 0xEE2C9350;
  that screen builds ~12 widgets). Nearby formats `t_x_%d` / `x_%d`: maybe a dev graphics/chapter viewer.
  Runtime: `scenes.py --all` + vtscan.lua VT=0x0217816C finds a MenuGraph object only in **synopsis** (step 15),
  but with d-pad presses there its redraw 0x02145CE4 and the getter 0x021465F0 never run (`--debugger` exec
  hooks, work/qa/syn_hook) and the bottom screen stays black: an unused chapter picker in the Synopsis screen.
  Unchecked: Synopsis later in the story (more chapters, +0x41 > 1).
  The Kitan episode grid is tile art, not these strings (marker run 2026-11-29). Save-error / "select scenario
  data" strings sit beside POPUPnn ids in separate functions 0x0211A810.. (save screen code); a save with corrupt
  slot data or header boots as "no save" with no message (work/states/corrupt2/3.dsv, 2026-11-29).
- `tools/debug/strwatch.lua` logs the first read of each literal-pool word that points at an arm9 string
  (pools from a scan of arm9 for the string address). `scenes.py --all` with it: 旧校舎 0x02177E88 = Old School
  dialog label (f4135); 旧校舎 Ｂ%sＦ / 全ての敵を倒せ！ read at the dungeon battle start (pc 0x02097E4C) but the
  panels show another table's text; Kitan greetings as known. Never read: save-corrupt / scenario-data messages,
  bag full, kill count, pitch hints, chapter names 0x021781C0.., %+3d％, ？？？/~女性~.

## Plan
1. ~~Find the progress field~~ (done, above): RAM-diff the save struct (0x02188614, size from the serializer) at (a) mid-s002,
   (b) battle prep after s002, (c) s004, using `$SKILL/scripts/emu.py` + `lua/probes/ramdump.lua` on fresh warps
   (`warp.py s002 --at ...`, then the s002 battle route). Confirm with `watch.lua` on the candidate: its reader
   should index the scenario/battle table.
2. From that reader, find the chapter table (scripts, battle id, prep/free-time flags) and document it here.
3. `tools/debug/scenes.tsv`: name → progress value (+ flags, party, money) + route; a Lua (`tools/debug/warp.lua`)
   that writes them at the title and starts Continue/New Game so the chapter card plays. Entries: each chapter,
   battle prep tabs (party, equip, items, save, config), shop, encyclopedia, schedule screen, quizzes (s204+),
   Old School Building, each ending, credits.
4. `warp.py --scene NAME` / `--all` runs each with a shot to `work/qa/warp/<name>/`; regen-all writes states and an
   in-game save (`work/saves/<scene>.dsv`) per entry.
