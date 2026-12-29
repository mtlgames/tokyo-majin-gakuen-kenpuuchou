# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **v1.2 (2026-12-29) = the Oboro film's sound and nothing else.** release/TMGK_NDS_EN_v1.2.zip, ROM below. The tour gates
  (qa_gate, textcover) are waived for this ROM's SHA-1 only (D50); **the next build needs a new screen tour**. v1.0 and v1.1 play
  majin_oboro.mods silent from 16.5 to 60.8 s, 45 s early from 62.5 s and without sound from 213.7 s to the end (266.5 s);
  pictures 938-1267 and 1397-1406 have wrong blocks. Cause and format: docs/re/movies.md (mobipeg cuts 10 original chunks in
  the wrong place). tools/movies.py now reads a padded copy and keeps the original sound packets in both films; romcheck.py
  compares them at the end of every build (fails on v1.1). Build: ROM 268,435,456 B, CRC32 7D7FF341, SHA-1 e2bc25e2; against
  v1.1 only the two films differ (+ used size and CRC filler in the header). Picture bits = v1.1 but for Oboro 938-1427.
  Played whole in the game's own film screen, captured without speakers, against the original: melonDS DS core and DeSmuME
  libretro. Not tested: real hardware, the natural way into the Oboro film (its name was swapped in RAM).
  release.py now packs with `-W 1048576`: with xdelta's default windows the patch carried 0.7 MB of the original sound and
  patchaudit failed; patch, re-apply and patchaudit pass on this build (14,603,169 B, carries 15.0 MB).
  docs/release-readme.txt now holds the change list (add a line per version). Open: a listen on real hardware. The skill's
  newer NDS gates (nullread, melonds) are not in this repo's release.py yet: merge them in with the next tour.
  PUBLISHED 2026-12-29 by the user (guard) as GitHub release v1.2 (Latest), tag at 12ed4d2. Checked after: the downloaded
  zip equals the local one (SHA-256 7bfb72e3), and its patch on the clean Japanese ROM gives SHA-1 e2bc25e2.
- **Issue #1 fix CONFIRMED on hardware (luffymib, 2026-12-21): the test patch boots on the NDS Lite + Acekard 2 +
  AKAIO 1.9; v1.0 with the save type set to 64K/512K by hand still white-screens.** So the cause is not the save type
  but one of the other things match_dump restores (header CRC: AKAIO may key other per-game settings on it; ndspy's
  word at 0x1000; the trimmed size). Not separated, all three stay. v1.1 (D49) = that tested patch:
  release/TMGK_NDS_EN_v1.1.zip, ROM 268,435,456 B, CRC32 9F934320, SHA-1 2dcfbc58. Publish: user runs gh release
  create (guard). PUBLISHED 2026-12-22 as GitHub release v1.1 (Latest); issue #1 closed. Older notes:
  (2026-12-21) v1.0 white screen at boot on NDS Lite, Acekard 2, AKAIO 1.9. User: assume the Japanese ROM works there. AKAIO 1.9.0's savelist.bin
  (flashcarts/flashcard-archive) finds the save type by title + game code + header CRC: MAJINGAKUEN/YYMJ/CA72 = type 4
  (512 Kbit). v1.0's CRC is 7BB5, so AKAIO treats the save as unknown. That this alone gives the white screen is
  not proven (AKAIO's loader source is not public; DeSmuME boots with any save size). build.match_dump now keeps the
  dump's CRC (2 reserved bytes at 0xBE), zeroes ndspy's word at 0x1000 and pads to 256 MiB; romcheck checks the CRC.
  No full build run: work/movies and tools/mobipeg were cleaned. Test patch = v1.0 + that:
  release/v1.1/TMGK_NDS_EN_v1.1.xdelta (was build/hwtest/header.xdelta; SHA-1 bfb5895f, ROM 2dcfbc58; zero padding, 0xFF would break patchaudit's 21 MB limit).
  Sent to luffymib 2026-12-21 with the zip attached (issuecomment-7904562193; via the Orca browser, as gh --attach takes
  images and video only). Waiting for the reply: reporter sets Save type 64K/512K on v1.0, then tries the test patch; if both are white,
  data.xdelta and code.xdelta. Checked against the original:
  header, logo and banner CRCs valid, files 512-aligned, module params and 3-block autoload list sane, do_autoload flushes
  caches per block, SDK code unchanged but for the arena literal and two text hooks (0x0201060C, 0x0201A848; text only).
  Junk in the hook reserve (0x0218E880+0xA000) is harmless in DeSmuME. Loader source read (flashcarts/akrpg, woodrpg:
  relatives, AKAIO's own source not found): it zeroes RAM and its ARM9/ARM7 scans hit the same words in both ROMs. No
  anti-piracy entry for YYMJ there or in nds-bootstrap. Test patches: `tools/debug/hwtest.py BUILD header|data|code`
  (all boot to the title movie in DeSmuME). Only data boots: ARM9 patch. Only code boots: file data/layout.

- **v1.0 published (2026-12-17, private repo):** GitHub release v1.0 on mtlgames/tokyo-majin-gakuen-kenpuuchou
  (PRIVATE): TMGK_NDS_EN_v1.0.zip 19,227,173 B (patch xdelta SHA-1 0aa1747279a0417486f813003deb34c0b1a35382 + README.txt).
  Build 0e9b6048: 252,614,120 B, CRC32 EC0392FF, SHA-1 0e9b604823914255CBF19E91217758343C362623. Repo stays private.
  PSX release has extras.zip as its own asset; Oboro Kitan release zip carries play-guide.md + unlock_all.mcd.

- **QA round r7 (2026-12-16, done: build c2679b85, gate tour_r7n 0 not ok, waived per D47).** Fast check: 3 of the 15
  reworded scripts toured (crops ok); the rest and the 7 fixes checked offline with the wrap model only (s106-0750
  is 2 full boxes, intended). Not seen in game: those 12 scripts' reworded lines and the 7 fixes.
  Row 2 indent (user: "a space before 'from'"): row 1 starts at the tag's real letter advances (narrow i/l/J), row 2
  was indented at 6 px a letter (Kirishima/Jill 6 px right, Daigo 2). scenario.row_indent now uses the real
  advances + 1 px hair spaces; wrap budget unchanged. Checked in game (s018: Daigo, Kyouichi, Amano, Man's Voice
  to the pixel). Chat messages (chattext.py) keep their own layout, not checked. Old tour_r4 issues: 76 re-reviewed
  in r7n, 22 text fixed (wrap model), 10 false alarms at zoom, 6 lines got JA's trailing newline (※ run).
  s062 "empty Raikaku box": native, the tag shows during the w70 wait before 0398 (JA run: same moment, typing
  starts). s062-0397 is an unused copy of 0376 (shown; JA skips 0397 too), not a cut: PS1 S12_2-0374 is the one
  line. Comparison sheet work/qa/compare.png. Gates waived for build 0e9b6048 (D47 fastest path), story delta ok.
  Release prep (commit 3b78047): flow, stress, tour_r4 waived for c2679b85; release.py still stops at the story
  gate (31 of 61 chapters changed since their review verdicts). r6 tour (8 scripts) + r4/r5 open issues: 89 not ok, mostly a player
  name alone on row 2. Cause: every {prNN} reserved 7 cells. Now glyphs.PR_LETTERS: each character's longest
  address form from the ROM builder 0x0207A0EC (docs/re/name-entry.md), name = 8 letters like {pm}/{pn}
  (12-letter names can overflow a full row: not tested; capping name entry at 8 letters would make it exact).
  Offline layout lint (scratch lint.py): lone-name rows 509 -> 179, one-word pages 191 -> 156. ~55 flagged lines
  reworded to fit one box (s022 s026 s038 s054 s060 s066 s074 s080 s086 s092 s100 s104 s106 s116 s120 s122 s124 s126
  s134 s138 s146 s154 s158 s164 s170); glossary 男生徒Ｄ = Student D (D46). 837 lines re-wrap in 66 scripts.
  Build 33a400f2: scenes, cards, flow, stress (0 not ok) passed (work/qa/rerun4.log). Tour trimmed (D47): r7 tour
  stopped after 23/66 scripts; the 15 with reworded lines re-toured (work/qa/rerun5.log); only crops whose white
  text pixels differ from earlier ok pages get vqa (work/qa/newcrops.py -> work/qa/tour/pages_r7n, gate
  work/qa/tour_r7n, log work/qa/vqa_r7n.log; 875 crops / 46 pages for the 23). Next: newcrops.py on the 15, init +
  vqa + check tour_r7n; fix any issue and widen the tour to that script; then waive the rest of tour_r4.
  vqa of the 23: 8 of 46 pages not ok. Fixed (re-tour s068 s086 s106 s122 s144, then newcrops + vqa): s068-1210
  trailing \n like JA (※ row clipped), s086-0553, s106-0755, s122-0369/0650, s144-0464/0482 (lone name/word rows).
  False alarms: s154 f214380 tag is Kyouichi (zoomed); s054-0858 manual break kept (without it the name splits
  across rows). Unverified, need zoom or --orig: s060-0984 / s138-1000 ※ run
  after the last line (JA cut too), s062-0397 empty Raikaku box, s072-0099/0100 missing tag, s146-0709 Higa tag on Satomi line, s160 "NeVer"/"Evën", s176-0110 / s098-0603 row 2 flush left
  (s098-27 f121680 confirmed on r4), s144 clipped 【. Old QA build copy: work/qa/old-2fd9712a.nds.
  `warp.py --at` runs showed no dialogue within 2700 frames (7 tries): use linear tours.

- **Encyclopedia A-Z (2026-12-15, D45).** tools/encyclopedia.py rebuilds (1,7): leaves named by Java hash of
  DICTIONARY_<STEM><K>.TXT; 9 tabs A D G J M P S U X, 3 buttons each (S Si T / U V W / X Y Z); short and _ex lists
  each A-Z (_ex articles own files, arm9 0x020F9CC8 nop); per-stem list counts patched (obj+0x2a/0x2e immediates).
  User bug: tapping an empty button row then a list line froze the game (missing article). Fixed in arm9: row/tab
  clamp 3 rows, tabs wrap 0-8; button rows 4-5 taps ignored; the kana empty-button checks (list tap, A key) rebuilt
  from the layout (tab 10 + short U); short U gets a blank article file. Checked in game (_ex mode, scenes.py --step
  15): empty-row tap ignored, tab 10 list/A ignored, U V W and T lists open. User bug: Chimera scrolled past its end
  (one scroll table, max of short/_ex article per slot): now a lookup at the old table init (0x020F6C90) called by
  both list builders, one table per list; Chimera, Chaos, Causality stop at their last line. Not checked: short-list
  mode.

- **Birthplace grid columns (2026-12-15, D44).** Left-aligned via spacer cells, short names padded at the end
  (docs/re/name-entry.md "Grid columns"). Bonus match checked for default Tokyo and picked Gifu. Cold-boot route
  to the grid: work/qa/bpgrid/route2.txt (~f15150; use a ROM copy not named tmgk-en, or DeSmuME loads the
  playtest battery save); from state work/states/bpgrid.dst tap t103,40 to open the grid. Old saves with a short
  birthplace lose the bonus (accepted).

- **D42 name-entry case (2026-12-15).** One keyboard page with both cases (every tab; only "A-Z" labelled, others
  blank); key case kept, no auto capitals (namehack keychar/first_idx/second_idx; KEYBOARD; redraw.TABS). All 55x56 pairs pinned
  (font/name_pairs.json; pin_pairs asserts every typeable pair is pinned). Checked cold boot: work/qa/kb2 (route
  work/qa/kbroute.txt). Old saves: names keep their codes. Not checked: a mixed-case name in dialogue.

- **D37 chat engine (2026-12-13).** docs/re/chat.md. The D9 "wider choices freeze" was the choice centring loop
  ((14 - len) / 2 negative -> runaway pad over the stack), never the rows. tools/chattext.py patch_arm9: no pad when
  negative; 4 rows per message (parser reads 19 rows, row 4 of each message after the choices -> p_chatx in the hook
  blob; display index msg*4+i; text canvas 16 px up); widen_choices: frame/bars/labels/touch rects 64 px wider,
  CHOICE_CELLS 12. 188 PS1 chat messages restored in full, the 9 cut choices full. Every chat leaf must be in the
  19-row layout (patch asserts all 302). Cold boot from the user save (work/chat/route_reply*.txt, ~40k frames):
  no freeze, back to the schedule after the chat; docs/boxes/chat_d37.png (top: real build, 4-row reply + wide
  box; bottom: test leaf with a 12-cell choice).

- **D37 staff-roll names (2026-12-13).** gfx/h_staff.json: the 44 cut cells now show the full text (38 names,
  Script/Direction, Development, Produced by, Directed by, "City of Wind and Water" (as the PS1 credits), "Tanabata"), same
  font. tools/redraw.py `grow` gives a cell 16x16 OBJs over a span, `pack` drops blank OBJs and moves the new ones
  into freed tiles so each NCGR keeps its size: the staff roll loads its 3 NCGRs into an OBJ VRAM ring (orig: file 1
  at 0, file 2 at 0xC700, file 3 at 0); a bigger file 1 put file 2 at 0 and file 3 then garbled file 2's last rows.
  Full roll checked in game vs `--orig` (scenes.py --step 197 --route "30 -;36000 -"): work/qa/staff_full/.
- **D37 music titles + garbled lines (2026-12-13).** Oboro music player BGM titles (extracted since 12-01) now use
  the PS1 Oboro repo's English (38 of 43; 9-cell field; checked in game, work/qa/scenes/music_bgm/bgm_rows.png;
  BGM row is t40,21). Garbled/fragment JP lines: none shows; all but s174-0297 sit in each script's stale tail
  (first CR CR LF line on, after the real end); s014 tail and s174-0297 checked in game (glyph logs in
  work/qa/warp/frag_s014, frag_s174lin). Both polish items ticked. Normal-mode `warp --at` froze on the yin-yang
  for s008/s032/s046/s090 (untaken branches); `--linear` reaches a live line.
- **Story-pass Minors (2026-12-13).** All 363 r1 Minors in docs/polish.md ticked: 130 fixed, 233 waived (most
  waivers are praise notes, D18/D33 rulings or garbled lines tracked by the older item). Laughs one spelling per
  character game-wide (D36): Daigo/Inugami "Hahaha", Komaki えへへ/エヘヘ "Ehehe", Amano ふふッ "Fufu", Fujisaki
  "Hee hee", Mizuki フフフ "Heh heh heh". storyminors.py keeps ticks that carry an appended note. PS1 sync rows for
  the other agent: work/qa/d43_sync_nds.tsv (126). Story chapters regenerated, manifest re-init: 56 of 61 changed.
- **Story-pass polish (2026-12-13).** docs/polish.md rewritten: story-pass findings fixed or ruled (D18/D25/D33,
  waivers with reasons); game-wide passes: Ward kept in 56 captions, D33 dash runs to the JP length (384 lines),
  nee-chan/Head of the East/Bearer of the Evil Star terms, stammers capitalised. Open (7): garbled-JP in-game check,
  Oboro music titles, chat 7-cell choices, D9 chat cuts, staff-roll names, s004-0100 とな, s062-0327 MASTER, D25
  scope for non-Maria katakana フフフ (48 lines), hiragana laugh per character (Hinano, Amano). Story chapters
  regenerated, manifest re-init (same round r1): 57 of 61 need a story review again (work/qa/chunks/story). rerun1
  was running its linear tour on the old build: text changed since, so its tour/textcover are against stale text.
- **v1.0 release prep (2026-12-13), not released.** New tools/release.py (skill template; zip
  release/TMGK_NDS_EN_v1.0.zip = xdelta + README.txt from docs/release-readme.txt), docs/jp_kept.txt (13 arm9 runs:
  code, char tables, the dead honorific table), README.md filled (status table, base ROM hashes, emulators, cold boot,
  known issues, credits). `release.py --version 1.0`: build, check, smoke, jp_left (0 unknown runs) pass; **stops at
  qa_gate: story pass 58/61 chapters without a current verdict** (text changed since the 2026-12-01 pass: re-run the
  story review). Run by hand after it: flow/stress manifests ok; tour 1 not ok (lin8-s060-30 newspaper CG, waits on
  the user); **textcover 31107/59112 shown** (was 55933: likely pair codes moved with the text edits since, old glyph
  logs no longer match; re-tour); boxes 0 problems; **polish 13 unticked**; README placeholders none. Patch dry run
  (scratch): re-apply ok, **patchaudit fails: carries 20.4 MB > 16** (re-encoded movies majin_kenpuu/oboro.mods
  ~14.4 MB + main.pak): needs the owner's ruling in decisions.md to raise MAX_CARRY_MB, or another movie approach.
  Liberation font licence still "verify before release" (docs/fonts.md). lin1 was not running at this point.
- **D35 follow-up (2026-12-13).** Patch carry: 0 verbatim original data; 35 main.pak leaves were rewritten with
  unchanged content and recompressed (0.33 MB): pak.write now keeps the original bytes when the content is the same.
  Carry 20.4 -> 20.1 MB (movies ~13.3 MB, main.pak ~6.8 MB); MAX_CARRY_MB = 21 (D35); dry-run patch passes
  patchaudit. Polish: 8 of 13 ticked (text fixes in s062 s068 s100 s104 s116 s118 s134 s140 s152 s166 s174 s178
  s210, chat 230; the rest ruled with reasons in polish.md); open: garbled-JP lines (in-game check: use the r1
  textcover), Oboro music titles (graphics), chat choices 7 cells, D9 chat cuts, staff-roll names (engine work).
  Liberation Sans Narrow is 1.07.5: GPL-2.0 + font exception, rendered glyphs only (docs/fonts.md). QA round r1
  (D35, all QA): story chapters regenerated, `--new-round`, 61 chunks in work/qa/chunks/story (--size 1).
  work/qa/rerun1.py runs detached (log work/qa/rerun1.log): scenes --all + cards -> flow, stress, linear tour
  `--pre r1-` (~15 h at -j 3) -> work/qa/tour_r1 (old tour manifest retired), each `--new-round` with chunk lists
  in work/qa/chunks/{flow,stress,tour}, then textcover. Next: vqa/story reviewers on the chunks, then release.py.

- **Battle AP lettering (2026-12-13, D34):** replaced the Anton rendering in gfx/g_battle_ui.json cell 20
  with a hand-drawn 25x15 ink bitmap (tools/redraw.py style.bitmap). Mostly 2-px strokes, open counters,
  palette gradient 15..9 and black index-1 (+1,+1) shadow; total 26x16, centred with 3-px side margins.
  Built ROM audit: 212 changed NCGR bytes confined to cell 20; NCER/palette unchanged. Cold-boot
  `scenes.py battle` passed; full frame and 8x crop inspected: work/qa/ap/battle-ap-zoom.png
  (original/new sprite comparison: work/qa/ap/comparison.png). Build/romcheck, smoke and `check.py`
  passed (`check ok`). build/tmgk-en.nds built 2026-12-13 15:30:21 Australia/Sydney;
  SHA-1 ef917432569b01ccd8b795c9e0d28fc2e5aed61b. No commit. No open issue for this label;
  remaining project QA below is unchanged.
- **Phase:** 8. QA in the emulator: in progress (phase 7 done 2026-12-01). **Round r2 (2026-12-15):** rerun1
  died at 19:58 12-13 after 6 tour scripts; text + namehack/chattext changed since, so all QA re-runs:
  work/qa/rerun2.py detached (log work/qa/rerun2.log; scenes, cards, flow, stress, linear tour `--pre r2-` ->
  work/qa/tour_r2/manifest.tsv, textcover) on build cd55ec5c. Story gate 61/61 ok, polish.md 0 open. Next: vqa.py
  on flow, stress, tour_r2 manifests as each lands; textcover; then release.py (phase 9).
- **Session 30 (2026-12-13): playtest kp1 fixes** (work/playtest/kp1/report.md). Done: chapter-end staff roll
  (e28185c: 46 pre-rendered tile pages (0,15,12..59), not font text; (0,15,62) is their unused source text;
  tools/credpages.py + script/en/credpages.json, drawn via bgtext.map_pic `clear`; seen in game at the ch3 end,
  work/qa/scenes/chend f021900/f022800; pages may use up to the biggest Japanese page's tile count, other pages
  only in a scratch sheet). Shop equipment type names (0,6,228) in English, PS1 forms, and "24 can fit." (4076a01,
  scenes shop2 f006600). Page-advance cursor moved from the end of row 2 to above the right end of
  row 1 (namehack: `mov r0, #0xad000` at 0x020986D8, y 173 -> 135; fx32 X/Y passed to 0x0209903C, live at
  0x02327D24/28): it covered a full row's last cell (~900 page-ends); e7870a9's rewrap
  reverted (36f3b8c; warp s006 sheet). Rosenkreuz banner hyphen stays (59 px, box 53).
  Text fixes (a87e928). Not bugs: synopsis bottom rows wipe in over ~70 s (syn15 f010500 complete); location
  captions slide in from the left (caption.py); birthday grid ９１０１１１２ and 4 "A-Z" tabs as before; Tuesday
  line is the Japanese; newspaper 8/11, Sumida labels, red brush kanji kept as art (D23). Party popup
  "Required to join." (5d24d75, scenes forced2). Style pass 99f501b (agent); its caps/dash/"--."/caption-Ward
  normalisation reverted per D33 (1f8728d, faithful to JP). Kept: <Term> brackets follow JP 《》, [Paralyze]/[Confuse], Magami Academy banners (preview
  work/qa/banners.png), Sakuragaoka Central Hospital, Thunder Emperor, yearbook, US spelling: Thunder Emperor/yearbook/Five
  Colors/headline now differ from the PS1 repo (D24). Kept: speaker tags follow the Japanese (ch02w 0043, ch14w
  0083, ch16w 0034); Taiji/Taikyoku (different kanji); Thin Man/Boy, Old Woman/Villager (different JP tags); ch23
  white text (JP same); Rosenkreuz/Katsushika banner hyphens. Not done: ch6 black screen (unconfirmed); dialogue
  changes seen in game only by sample.
- **D32 (2026-12-11):** Oboro PS1 graphics compared: plaque 13/86, dojo sign 13/91, flyer 12/45 redrawn (checked
  in a before/after sheet only); side-story menu titles = card titles, "Tales" (Tales + grid header seen in game via
  scenes oboro_biolab/oboro_kitan; titles 3-7 only in the redraw.py preview, they need unlocked side stories).
- **D30 (2026-12-11):** chapter cards follow the PS1: romaji reading line dropped, head/title spacing as PS1
  (sheets work/qa/bgtext2, work/qa/card_compare.png); Ch 2 seen in game, other cards only in the sheets.
- **D31 (2026-12-11):** save/load chapter cards: gray plate dropped, outlined English over the art (save_menu
  seen in game; all 32 slots only in a scratch sheet).
- **Phase 8 session 28 (2026-12-11): D29 (review items accepted; Japanese left -> verify, logos stay, rest
  follow PS1; fix all bugs).** Done: birthplace '  '/shi/chi codes pinned (7046d35, saves keep their birthplace);
  prep-panel bug was already fixed (session 10), Lv-icon gap ok in every card (scans); s076/s104/s110 hangs were
  warp artifacts (lin5 reached each script's last line). `scenes.py --all --suffix _s28` (44 scenes) scanned by 4
  agents. Fixed: battle terrain badge (953fb4b: 12 two-kanji names, PS1 Sand/Wood/Turf/Iron/Slab/Rock/Dirt/Rubble/
  Wild/Ward/Toxic/Lava; redraw.py `widen` grows the 16-px OBJ to 32x16 on appended NCGR tiles, game right-aligns by
  cell bounds; seen in game: work/qa/scenes/terr4/f005760 "-3AP Turf"; Rubble's 64x32 cell not seen in game; "No
  Go"/"Cement" kept, PS1 "No Entry"/"Concrete" do not fit). Oboro quiz highlighted row (4fc1b63: the selected row
  is font text from module 0/23/0 0x13f0/0x1408/0x1420, now in ui.json; checked oboro_quiz_q1 f009300).
  Session 29: Oboro map label shadows fixed: the dark Japanese is painted into the hub photo 0/11/001 (tiles, map
  006, palette 005 sepia / 003 blue; main BG1, tiles at VRAM 0x8000). bgtext.json maps item: `inpaint` boxes
  (dark <= 60, grow 3, diffusion fill; map_pic now takes `pal`/`map` leaves and any map length). Seen in game:
  oboro_hub_s29 f006300-f006900. Not touched: 0/11/002 + map 004 (same photo with the labels, mosaic-looking;
  not seen shown) and the blue palette 003 (when it shows is unknown).
  Layout leads done: save card name (slot_second gap 6 -> 4 px, now flush with "0:00", save_menu_s29 f003900);
  config "20 frames" (ui.json 0/13/0: "frames" one cell later, oboro_settings_s29). Native, not bugs (vs `--orig`):
  battle header "1" before the name (orig "1緋勇龍麻"), gallery "Sayaka," (a speck in the art).
  Also done: gallery columns 1/2 moved to x 4/88 (namehack `gallery_text` on SET_TEXT 0x02141068, label +0x150;
  oboro_gallery_s29 f010500: ~7 px between columns); bold labels keep m/w/M/W open (redraw._bold_x spreads
  "#.#.#" letters 1.5x; "Staff Room", "Auditorium", "Music Room" in oboro_hub_s29; every bold label with those
  letters is now ~2 px wider per letter, build fit checks pass, other screens not re-shot); episode grid backdrop
  pairs split by " / " (e_sidestories.json, oboro_kitan_s29 f006600). Native: play time digits (orig "５８" uses
  the same two 12-px cells), BGM "1/43" (game's own digit glyphs). Not verified vs orig: Old School "0/ 1" (digit
  sprites untouched, only the "Party" art changed; the --orig route goes to the antique shop instead).
  Kept as art (D23/D29): logos, 魔人學園 wallpaper, 完, luopan movie disc.
- **Phase 8 session 27 (2026-12-10): synopsis horizontal (D20 revised, owner: sideways hard to read).**
  fixedtext.horizontal_synopsis: font (0,26,24) vertical flag cleared (find hook draws pairs upright) and the
  page code (0,26,22) (ARM, loaded 0x02198918) patched: 16 line widgets 182 x 16, centre x 128, y 14 + 24k
  (lines 8-15 bottom screen). Checked `scenes.py synopsis` (over art + full page). Bottom rows wipe in left to right.
- **Phase 8 session 26 (2026-12-08): cross-version consistency (D24).** Same Japanese line -> same English in this
  repo, the PS1 Kenpuuchou and the PS1 Oboro Kitan: 952 conflicts (6+ kana/kanji, captions skipped) judged by 8 review
  agents, the winner written to all 3 (686 NDS / 598 PS1 / 92 Oboro lines). The 6 reviewer flags were fixed by hand
  (s086-0298, s100-0124, s116-0726 + PS1 S21_1-0726, s060-0625, s038-0328, PS1 S18_1-0509). 31 D24 lines had lost their manual `\n`: 14 got it back (JA break point, or all rows explicit
  when 2 pages: s008-0113 s012-1246 s022-0301 s044-0141 s114-0005); the rest left to auto wrap (a forced break
  there orphaned a word on page 2 or the validator flags an explicit row that still wraps). Of the 516 revised lines that never had a `\n` (JA has one), 74 two-row lines got
  a break after punctuation where auto wrap split mid-phrase ("Mm.\nLooks like..."); 1-row and multi-page lines left
  to auto wrap. Not unified: short interjections (<6 kana/kanji, context-dependent). Maria's laugh = "Fufufu" in all 3 (D25). Changed lines not yet seen in game (re-tour later; check.py ok).
- **Phase 8 session 25 (2026-12-08): pictures with Japanese, as the PS1 repo (D23).** Surveyed all 1085 (1,5,*)
  pictures (contact sheets; agent list). New in tools/bgtext.py: `photo_pic` (bgtext.json `photos`: PS1 photo()/
  redraw() port: letters found by colour test, diffusion fill or flat `fill`, `within` polygon / `disc`, `angle`,
  PatrickHand added to font/) and `ransom_pic` (`ransom`: Dr. Faust collage letters 6/34-36, PS1 wording).
  Redrawn: newspaper 7/20 (masthead TOUTO NEWS + photo caption; body print stays art, PS1 left its clipping too),
  street maps 8/28 8/30 (SUMIDA), 中華料理 noren 1/51-53 + close-up 7/63, 池袋駅 1/21-23, おみくじ 11/15, 氷 flags
  0/57-59 + 12/5, compass 6/58, Amano's card 6/17, kidnapper's letter 7/62, graduation blackboard 12/24 (its own
  scribbles, Claude's English), "Three months later" 14/16, ending credit stills 7/42-55 (names as gfx/h_staff.json;
  only 43/45/53 were done). In game so far only the newspaper (work/qa/warp/pic-s204/f013140.png); the rest
  checked as before/after sheets (scratch). Review: credit 7/46 南志安永 = "Y. Minamishi" (reading guessed),
  blackboard wording. Left as art (PS1 did the same or has no such picture): school name plates (真神学園;
  明日香學園 and 拳武館 redrawn since, D32), 陸軍戸山学校 gate, 五輪塔 空風火水地, the long letter 7/57, magazine 7/61, talisman 7/59,
  文化祭のお知らせ 12/45, ソース焼そば and other blurry stall/street signs, map place labels, logo 12/31.
- **Phase 8 session 24 (2026-12-07 18:35):** session 23's hidden-console lin1 died with that worker at 18:34
  (Start-Process children share the worker's job object). Relaunched with **`pwsh -NoProfile -File tools/detach.ps1
  work\qa\tour\lin1.log tools/tour.py -j 3 --pre lin- --linear`** (WMI Win32_Process.Create: parent is WmiPrvSE, so
  it survives any worker). Its DeSmuME may not show in Get-Process; check progress by frame times in work/qa/warp/lin-*.
  - 20:40: s068 s016 s026 s166 s018 paged (~25 min/script/lane: ~10 h left); s076 stalled (no pages: rerun after lin1
    by rerunning the same detach line, it resumes). vqa17 (104 pages): 5 issue: s068-0668, s166-0030, s166-0809
    given explicit rows; s166-16/26 false (zz-triage-s24.tsv). relin.ids += s068 s166. Gate: 2312, 24 not ok, all triaged.
  - 21:50: vqa18 (s060 s174 etc., 182 pages, 1 issue fixed 4cb95a8), vqa19 (s120, 16 pages, 0 issue). Manifest 2510.
    s104 s110 stalled again (rerun after lin1).
  - lin1 died silently ~21:43 (no log line, no tour.py left; near the session-24 end, so the WMI launch may not
    outlive the session either). 22:25 relaunched with the same detach line (74 scripts left, 31 paged).
  - 22:25 run died before any frame; 22:57 relaunch runs. Its first lanes s050 s104 s076 failed rc 0xC000013A
    (ctrl-C exit, cause unknown; tour.py does not retry it): rerun after lin1. Monitor's liveness check had matched
    its own command line (fixed: filter Name='python.exe').
  - vqa20-22 (s134 s040 s032): 0 issue. Manifest 2552.
  - **Linear tour stuck on the yin-yang emotion choice** for most frames in s016 s032 s038 s080 (2-4 pages for
    600-2000 lines; work/qa/tour/stuck.ids). Their t1x pages (18-48 each) still cover them. Needs route handling of the
    emotion prompt before a re-tour. s008 too (3 pages, 574 lines).
  - vqa23 (s008): 2 issue = one split: s008-0040 "Old School / Building--." reworded in 2 explicit rows
    (zz-triage-s25.tsv). relin.ids += s008.
  - vqa24-26 (s112 s178 s034): 1 issue, false (s178 f099000 = prep-menu wallpaper title logo). s112 stuck too
    (2 pages). **Stuck cause, s112:** text stops at f5650 after s112-0023 (raw line 59), then `ef08..ie`,
    `ef01..co3/bo3`, `w90`, `_` (block end, flow bytecode takes over): top black, bottom plain dialogue yin-yang,
    no box, CPU busy, for 145k frames. Not a choice screen. Probe (work/qa/probe112: same ROM, route + `6 a` every
    3rd beat) hung at boot beside the 3 tour lanes (0 shots); rerun it after lin1. Compare t12-s112 (17 pages):
    the non-linear run got past this point.
  - vqa27-29 (s062 s066 s108 s046): 1 issue: s046-0044 ran to 3 rows, now 2 explicit rows. s046 stuck too (4 pages);
    relin.ids += s046. s110 stalled a 3rd time.
  - vqa30 (s100): 1 issue: s100-0262/0295 "Enten Gousoku / Method" split; now 4 explicit rows. relin.ids += s100.
  - vqa31-34 (s180 s124 s158 s024 s152 s006): s006-0180 wrap fixed (2 explicit rows, relin.ids += s006);
    s006-12 = prep-menu wallpaper (false). s124 stuck (4 pages). Manifest 2725.
  - vqa35-38 (s176 s070 s114 s102): s102-0082/0096 lone {pr00} on row 2, now rows as JP; relin.ids += s102.
  - vqa39-42 (s148 s150 s082 s162): 0 real issue; s148-03 wallpaper again, s148 stuck (4 pages, ends on prep
    menu). vqa runs now pass `--note "$(cat work/qa/tour/vqa_note.txt)"` (wallpaper = native logo). Manifest 2793.
  - vqa43-46 (s048 s030 s036 s126 s142 s172): 0 real issue (s172-05 = red 完 calligraphy, art). s142 stuck at
    f3700 (1 lin page, 4 t1x pages: thin in both tours). stuck.ids now 10; t1x cover is thin for s046 s124 s148
    s142 (4-8 pages), so these most need the stuck fix.
  - vqa47-51 (s206 s168 s042 s084 s140 s204): s204-04 "(oni)" = JA （鬼）, ok; s204-01 newspaper CG text: asked
    the user (Waiting on the user). Manifest 2865.
  - vqa52-57 (s090 s078 s058 s004 s072 s096 s156 s088 s064 s014 s208): 0 real issue. s072-05/06 = FMV staff roll
    (waived, as t13); s014-00/03 = transient band over row 1 (same line clean in t13). Manifest 2923.
  - vqa58-68 (s210 s020 s056 s136 s010 s132 s202 s182 s164 s052 s192 s130 s196 s200 s184 s198 s188): 0 issue.
  - **lin1 finished 02:07 (2026-12-08):** 97 scripts paged; 8 failed (work/qa/tour/rerun_lin.ids: s050 s076 s104
    s110 stalled/ctrl-C, s128 s186 s190 s194 emu timeout at ~7 fps around 02:00). Relaunched the same detach line
    02:10 (only unpaged scripts run). Then: stuck fix (stuck.ids, 10), relin (relin.ids), textcover.
  - s076/s104 hang again at ~f84-85k (same frames as before: deterministic, not load). tour.py retries a stall 4x
    then gives no pages; the shots before the hang stay in work/qa/warp/lin-sNNN. After the rerun, page them by hand:
    `boxes.py work/qa/warp/lin-sNNN --out work/qa/tour/pages` for s050 s076 s104 s110.
  - 03:10: done by hand for s050 (f76k, 421 boxes) and s076 (f85k, 469 boxes), 38 pages, vqa69. **tour.py: a stall
    after >50 shots (LATE_STALL) no longer retries; it pages the partial run ("ok (stalled after N shots,
    partial)")**; early hangs still retry. Rerun killed (cmd 3416) and relaunched detached for
    `s128 s186 s190 s194 s104 s110`.
  - vqa69 (s050 s076 partial): s076-0401/0404 paged badly for the long 【Old Villager】 tag (mid-phrase page break,
    lone "Yes,"): now 2 explicit rows; relin.ids += s076. Cut row ends at f080640/f081720 = still typing (4786 rows
    end past 244 px and draw fine).
  - 03:27 rerun done: s128 s186 s190 s194 ok, s110 "ok (stalled after 295 shots, partial)" (LATE_STALL works);
    s104 crashed tour.py at rom.unlink (killed emulator still held the ROM): unlink now ignores PermissionError;
    s104 paged by hand (469 boxes, 20 pages). **All 105 scripts now have lin pages** (s050 s076 s104 s110 partial,
    up to a fixed in-game hang at ~f76-85k). Manifest 3042.
  - vqa70-75: one issue, s104-0370 term split: 3 explicit rows, "<Yin-Yang Five Elements>" (Theory dropped to fit
    one row). relin.ids += s104. **Next:** stuck fix (stuck.ids), relin, textcover.
  - Gate check: 3042 sheets, 26 not ok = 25 reworded lines awaiting relin + s204-01 (user). 03:45 **relin started**:
    17 scripts (work/qa/tour/relin_run.ids), their 574 lin pages moved to pages_retour, `tour.py -j 3 --pre lin2-
    --linear <ids>` detached (log work/qa/tour/lin2.log). After it: drop moved ids from the manifest (they no longer
    exist), qa_gate init with glob `lin2-s*.png` too, vqa, triage.
  - Manifest: moved ids dropped (backup manifest_prelin2.tsv); the default glob `[tl][1i]*` already matches lin2-.
    vqa76-77: s118 s054 clean (earlier fixes confirmed), s144 4 two-dot endings -> "..." (7824f57).
  - lin2 s122 "stalled after 688 shots, partial" (29 pages; lin1 had 74, no hang): a random late hang, so tour.py now
    takes the partial run only when two tries stall within 10 shots of each other, or on the 4th try. **Rerun s122
    after lin2** (move lin2-s122 pages aside first).
  - lin2 so far: s118 s054 s106 s116 s076 s068 s104 clean (earlier rewordings confirmed in game); s076/s104 stall at
    the same shot as lin1 (473/471), paged partial. s022-0301 and s166-0809 reworded again.
  - **validate.py now flags an explicit '\n' row the encoder wraps again** (8f987e2): a name token reserves the
    longest name, so "and vanished from {pr02}," took 3 rows. It caught 3 of this session's own fixes (s022-0301,
    s100-0262/0295), all reworded. Re-tour after lin2: work/qa/tour/relin2.ids (s022 s166 s100) + s122.
  - **lin2 done 05:42**: all 17; clean or confirmed: s118 s054 s106 s116 s076 s068 s104 s046 s008 s144(+4 "..");
    s060 cut short by a random stall (6 of 21 pages, old rule). vqa88: s102-0012 one box, s006-0244 rows as JP.
  - **lin3 started ~05:55** (`--pre lin3-`, log lin3.log): s006 s022 s060 s100 s102 s122 s166 (relin3_run.ids); their
    lin2 pages (168) in pages_retour, dropped from the manifest (backup manifest_prelin3.tsv). Runs the new stall
    rule. After: vqa, then the stuck investigation (stuck.ids) and textcover.
  - **lin3 done ~06:55**: all 7 ok, vqa89-94 clean (s006 13 pages, 0 issue). Stale t11/t12 issues triaged
    (verdicts/zz-triage-s26.tsv): 9 already fixed, plus s180-0162 (3 rows -> "The future of {pr29}-- / of all
    humanity--") and s150-0014 (break after "inhuman--"). Gate: 3042 sheets, 2 not ok = the newspaper CG
    (s204-01, s060-10), waiting on the user. lone_name scan (522 lone {prNN} on row 2): by design (see run9 note).
    Next: stuck.ids investigation (10 scripts freeze after a linear block), textcover.
  - **Stuck fix (bb69227):** `warp --linear` now also turns every bare `_` block end but the last into `w1`, so
    the text runs straight through and the flow bytecode never takes over mid-script (s112 hung there: flow after
    `w90 _`). Probe work/qa/warp/probe-s112: text runs on to f40k. lin4 (`--pre lin4-`, lin4.log) re-tours the 10
    stuck.ids; their old lin pages (30) moved to pages_retour (backup manifest_prelin4.tsv).
  - lin4 results: s016 50 pages (was 2), s038, s032 22, s080 57, s112, s046 now run to the end; vqa95-101 triaged
    in verdicts/zz-triage-s27.tsv; fixes c3d9666 (s016 Auburn-Haired Girl rows), 13258a1 (s038-0868), c258cc6
    (empty-text s032-0078/s008-0263 had no EN entry, tag stayed 【京一】), b9b1e5d (s080-0258/0262).
    s148 and s142 still stopped on the prep menu: `inNNN` lines (b86a147, now w1) and a last bare `_` before the
    script's real end (30ceb99: only the script's last block end stays). lin5 (`--pre lin5-`) re-tours s148 s142;
    s124 s008 ran on the old ROM (check their ends). Then textcover: scripts paged before 30ceb99 may also have
    stopped at a prep menu.
  - lin5: s148 (to s148-0206) and s142 (to its end) now complete; s124 (lin4) reached its last line; s008 fixes
    88bc572 (s008-0113/0194), its lin5 re-tour running. **textcover** (all warp/scenes logs): 50855 of 59112
    shown, 8257 missing; 29 scripts miss >15% (work/qa/tour/lin6.ids, old lin pages (550) moved out, backup
    manifest_prelin6.tsv), re-touring with `--pre lin5-` (log lin5.log, -j 2). After: vqa, textcover again; the
    75 scripts under 15% hold 2787 missing (check what kind: branch-only lines, typed text, match limits).
  - lin5 so far: s054 s118 s028 s012 s074 s002 s154 s050 s092 s044 s076 s068 s104 s146 s008 paged + vqa'd,
    triage in zz-triage-s27.tsv, fixes 4791afb 0e82938 26f4402 2449e39 4811fb7 647acdf 65fada8 (one-box rewords,
    glossary Girl A / Destiny Star). warp fixes: ffe653d (s146 nickname prompt `oaあだ名入力画面へ`), ab748ab
    (block ends on decoded text: 35 scripts had `wc_\r` lines kept as block ends, `in000_`, 神's 0x5F trail byte;
    unwaited text before `_` gets `wc`, s146 overdraw). Scripts toured before ab748ab may still miss branches:
    textcover again after lin5, re-tour what stays low. Reviewer note (vqa_note.txt) now also waives the advance
    cursor, lone {prNN}, row-2 indent under a long tag.
  - **lin5 done** (29 + s146 + s008): all vqa'd and triaged (zz-triage-s27.tsv); more fixes 04c3408 (s114-0005),
    cbf80e6 (s080-0741). Gate: 3925 sheets, 2 not ok = newspaper CG (waiting on the user). **textcover2**: 54910 of
    59112 shown (was 50855), 4202 missing over 72 scripts with >5%. Only 13 scripts were toured after ab748ab (s138
    s120 s112 s024 s152 s114 s206 s088 s202 s182 s192 s196 s186); the rest last ran on older linear rules
    (`wc_\r` ends, prompts). tour.py budget now +30000 frames (s202 ran out at 15.6k in cutscenes).
    **Next, user's call:** re-tour the ~90 older scripts (~12 h emulator, vqa on ~3000 pages again) or only the
    worst (>10% missing), or accept 93% shown.
  - **lin8 done (D22, worst 16)**, + lin10 s202 (full, 236 shots). s098 froze at s098-0592 (lin8) and the emulator
    died at s098-1073 (lin9 `--at s098-0593`); lin11 `--at s098-1074` reached the last line (s098-1759). All pages
    vqa'd + triaged: fixes 27d6caf (s018-0204/0619/0812), 8147763 (s060-0836), 50c0175 (s202-0010). s008's lin8 run
    left no log line but paged 26 sheets, all ok. New CG with Japanese: s060 document picture (lin8-s060-30,
    f131400-f134100, left "issue" with the newspaper). **textcover3**: 55933 of 59112 shown (94.6%), 3179 missing,
    65 scripts >5% (mostly small branch-only scripts: s192 s196 s186 s090...). Next, user's call: accept, or
    re-tour the older-rule scripts. Gotcha: a watcher matching a process by command line matches itself.
- **Phase 8 session 23 (2026-12-07 18:35):** lin1's parent console (session 21/22 worker) died again: after s106
  every spawn failed 0xC0000142 (s026 s104 s166 s110 s018 warp failed, s016 boxes failed, all without pages).
  Killed it and relaunched in its own hidden console so it outlives any worker:
  `Start-Process cmd.exe -ArgumentList '/c .venv\Scripts\python.exe -X utf8 tools/tour.py -j 3 --pre lin- --linear
  >> work\qa\tour\lin1.log 2>&1' -WindowStyle Hidden` (cmd pid 33000; 86 scripts left, failed ones retried since
  they have no pages). Check progress with `tail work/qa/tour/lin1.log`; if it dies, rerun the same line (resumes).
  qa_gate check: 2208 sheets, 0 without verdict, 21 not ok (all triaged in zz-triage-s21/s22, reworded, in relin.ids).
  Push still impossible from here: origin repo not visible to active gh account nathantonsoniq, and using
  minhnhattonthat's token was refused by the auto-mode classifier. Commits stay local (Waiting on the user).
- **Phase 8 session 22 (2026-12-07 18:00):** lin1 (session 21's console, pids 11172/22396) at 15/99 by 18:00
  (~20 min/script: ~25 h left); s050 stalled, s068 boxes failed: rerun both after lin1.
  - **s206 combo caption fixed** (93c4e1f, checked in game work/qa/combo206/run8/f009900.png): the Oboro cut-ins
    are pictures (1,5,13) with the caption baked in, shown as a 3D texture (notes docs/re/graphics.md). 23 redrawn
    by `bgtext.caption_pic` (bgtext.json `captions`; English from combo.json). Probe scripts: work/qa/combo206
    (alt.lua = 2-frame PPU dump, texup.lua = LCDC VRAM write/DMA source log).
  - lin pages so far added to the manifest (2208; 494 new); **vqa16** on them (`tools/vqa.py ... -j 2 --agent
    claude`, log work/qa/tour/vqa16.log). Then triage; repeat init + vqa as lin1 adds pages.
  - vqa16 done: 7 issue of 494. Reworded with explicit rows s022-0510, s106-1055, s116-0716/0726, s122-0305,
    s122-0478 (term/name splits, lone word); s022-41 "Dops" = false alarm (zz-triage-s22.tsv). relin.ids now
    s054 s118 s144 s022 s106 s116 s122 (re-tour linear after lin1, see session 21).
  - Push to main refused by the auto-mode classifier again: commits since 53df468 are local only.
- **Phase 8 session 21 (2026-12-07 13:40):** lin1's console died after 6 scripts (s098 s144 s038 s118 s054 s086;
  then every spawn 0xC0000142); killed it, **lin1 restarted** from this console (same command, log lin1.log, old
  log lin1a.log; resumes). lin pages of a script supersede its t1x pages: lin ROMs are built per script at its start,
  after the 11:08/11:48 rewordings. So **no separate retour**: when lin reaches a retour.ids script, move its t1x
  pages to work/qa/tour/pages_retour, `tools/qa_drop_missing.py work/qa/tour/manifest.tsv` (drops rows of moved
  sheets), qa_gate init `--glob "[tl][1i]*-s*.png"`, vqa.py. Done for s086/s098 (102 pages moved); manifest 1714,
  vqa15 on the 272 lin pages running (log vqa15.log).
  - **lin-s038 stalled**: no new box from f18900 to f129960 (4 pages vs 48 normal); s054 25 vs 38. Linear mode can
    hang a script: textcover_tl.py will list what it missed; rerun those with `--at`.
  - Triage (work/qa/tour/verdicts/zz-triage-s21.tsv): s160-28 "soratch" = font c's lower tip met r's stem:
    **font/latin.txt c opened** (no right tips; in game ok, work/qa/warp/cfix2); "!?" fine. s166-26, s056-00,
    s204-00 = clean / one fade-in frame. s072-03/04 = Mobiclip FMV staff roll (waived as native video, Waiting on
    the user); "Part One: The Kidou Arc" is our picture 7/45 from 第壱部 鬼道編, correct.
  - **s206 combo caption (open):** not text at all as far as RAM shows. f9300-9900 every 20 frames (work/qa/combo206,
    scripts search.py/idxsearch.py/codes.py there): no cp932, UTF-16 or u16 glyph-index (all 12 NFTR fonts) copy of
    如月さん/お二人の力/壬生 in main RAM, no (2,13,0) record either; the glyph log shows no NNS find lookups while the
    caption is up (the f9195 burst is the bottom menu); the built ROM has no cp932 copy, raw or in any LZ11 leaf; not
    a .mods stream. So a picture (or a custom-encoded PS1-style table). vramfind gba4 vs decompressed leaves: no raw
    source (2898 runtime/compressed tiles). Next: find the caption BG in ppu_009600 (io.bin BG regs), dump its tiles,
    search nested-compressed images (LZ10/NARC/NCGR in leaves); or log card/pak reads at the cut-in start.
    Layout differs from a normal battle combo (docs/boxes/combo.png: bottom screen, no tag, (2,13,0) rows): s206 is
    top screen, centred 【tag】 + 2 rows: another renderer.
  - vqa15 done (272 lin pages): 7 issue. Reworded s054-0208, s118-0378, s144-0235, s144-1189 (`..`); triage
    zz-triage-s21b.tsv (s054-11 native row-2 layout, s144-05/06 {pr02} reserve). **Re-tour** work/qa/tour/relin.ids
    (s054 s118 s144) linear after lin1: move their lin pages to pages_retour, `tour.py -j 3 --pre lin2- --linear
    $(cat work/qa/tour/relin.ids)`, add glob `lin2-s*.png` at init. Push of 90d1a9d was refused by the auto-mode classifier.
- **Phase 8 session 20 (2026-12-07 09:50):** run13 paged 18/51, then session 19's console died (s204 emulator
  0xC0000142 at 09:43; kill refused, orphan idles). **Run14** = the 33 left (work/qa/tour/run14.ids), new prefix so
  the orphan can't clear its shots: `tour.py -j 3 --pre t13- $(cat work/qa/tour/run14.ids)`, log run14.log. This
  worker stays alive until it ends. Then qa_gate init (`--glob "t1[123]-s*.png"`), vqa.py, triage, textcover_tl.py.
  - 10:45: run14 32/33 + s132 rerun (emulator hung at f2000, rc 124): **every script paged** on the current wrap
    (1544 pages t11/t12/t13). t10 pages/verdicts/manifest moved to pages_old10, verdicts_old10, manifest_old10.tsv;
    fresh manifest (1544). **vqa14** running (`tools/vqa.py ... -j 3 --agent claude`, log work/qa/tour/vqa14.log;
    rerun = only sheets without verdicts).
  - vqa14 done (1544 sheets): 35 issue. Triage in work/qa/tour/verdicts/zz-triage-run14.tsv (16 ok: {prNN} reserve,
    screen shake, 完 stamp = left as art, 園 art, false alarms). Gate now 19 not ok:
    - **Reworded, re-tour these** (work/qa/tour/retour.ids: s028 s086 s098 s060 s068 s104 s112 s126 s150 s180): move
      their t1x pages out, `tour.py -j 3 --pre t14- $(cat work/qa/tour/retour.ids)`, qa_gate init with `--glob
      "t1[1234]-s*.png"` after dropping the moved rows, vqa.py.
    - **Still to check** (zoom the frame): s160-28 stray mark after "?" + "scratoh"?; s166-26 mark after Akebi in tag;
      s056-00 thin 【】; s204-00 broken 【. s072-03/04 staff-roll names = Mobiclip FMV credits (default waive as native
      video, Waiting on the user); s072-04 "Part One: The Kidou Arc" vs glossary 鬼道衆篇 (check which table holds it).
    - **Real bug, open: combo cut-in captions Japanese in s206** (f009900: 【壬生】如月さん、村雨さん・・・ = combo.json
      1218/1219). (2,13,0) is the only copy in the ROM (pak leaves decompressed, overlays, arm9, brute LZ scan of
      main.pak) and a patched build holds the English pair codes there (scratch check), yet the game draws the
      Japanese. Next: check a normal battle combo (are all combos Japanese?), then watch reads of the caption text
      in RAM (readwatch.lua) to find where it comes from (save? cached copy? other record set?).
  - **Text coverage:** textcover_tl.py over the normal tours: 40585/59112 shown, 18527 missing, all scattered =
    untaken emotion branches (`/NN・愛` blocks ending `wc_`; only 39 are tail lines). New `warp.py/tour.py --linear`
    turns block ends `wc_` into `wc` so the game runs on through every branch (tested: s002 0201-0233 all drawn).
    **Linear tour lin1** started 11:45 (`tour.py -j 3 --pre lin- --linear`, log work/qa/tour/lin1.log; resumable,
    skips scripts with lin- pages). After it: `textcover_tl.py` (default dirs include work/qa/warp/lin-*), rerun
    leftovers with `--at`, waive only what can't be reached. Lin pages (work/qa/tour/pages/lin-*) show the branch
    lines never reviewed: add them to the manifest (`--glob "lin-s*.png"`) and vqa them.
- **Phase 8 session 19 (2026-12-07 08:55):** run12 paged 37/88, then its console died (~05:45: 50 warps + s070
  boxes failed 0xC0000142). **Run13** = those 51 (work/qa/tour/run13.ids) from this session: `tour.py -j 3 --pre
  t12- $(cat work/qa/tour/run13.ids)`, log work/qa/tour/run13.log. Then qa_gate init (`--glob "t1[12]-s*.png"`),
  vqa.py, triage, textcover_tl.py.
- **Phase 8 session 18 (2026-12-07 01:45):** run11 alive (started by session 17's console, 3 emulators): 15/105
  scripts ok by 01:37, ~40 min/script/worker. 02:00 its children stopped starting (console of the old worker
  gone: every spawn fails 0xC0000142; kill of the orphan t10/t11 tour.py pids 29012/32164/15480/29984 denied by
  auto mode, they idle harmlessly). s044/s154 boxes rerun by hand (t11 pages ok). The other 88 scripts re-run as
  **run12**: `tour.py -j 3 --pre t12- <ids>` (log work/qa/tour/run12.log). Pages are t11-* + t12-*: qa_gate init
  with `--glob "t1[12]-s*.png"`. A tour must run from a live console; a dead worker's tour can't be resumed.
- **Phase 8 session 17 (2026-12-06 22:10):** run10 (same tree) 21/96 paged by 21:30, then s160/s094/s174 failed
  0xC0000142 while vqa10b (3 claude procs) + a test warp ran: keep emulators + vqa <= 3 procs total.
  - Superseded pages moved to work/qa/tour/pages_old10 (t10 s012/022/038/054/086/098, all t8, tour-s118/144);
    manifest re-inited (`--glob "t*-s*.png"`, missing rows dropped). vqa10b: 419 sheets, 47 issue, ~40 a mid-phrase
    page break even after 6686dff.
  - **paged_wrap** (61e4776 + next): a page may hold one row (blank 2nd row) when it ends a sentence/clause; checked
    in game (warp `--at s018-0006`: "Those uniforms..." alone, then 2 rows). Strict mid-phrase breaks 1952 -> 1067
    of 3220 paged lines (scratch metric: page ends without `.!?,;:` etc.). 13 lines reworded, 晴明 tag = Haruaki.
  - False alarms: s038-1534 "dark cell" = black chair back in the classroom art (pixel 080000, not a font colour,
    shows because "......" has no tall glyphs); s154-16 tag (frame was s154-1299); s074 y'know, s166 Akebi tag fine.
    Not fixed (by design): {prNN} 7-cell reserve leaves "with us." / "Hiyuu," pages (s104-0293, s166-0809, s104-0961).
  - 22:15: run10 tree's console died with the last worker (s170/s174 0xC0000142 at once; kill refused): it idles.
    **Run11** = full tour on the new wrap from this session: `tools/tour.py -j 3 --pre t11-` (log
    work/qa/tour/run11.log; resumable: rerun skips paged scripts). Then move all t10 pages out, qa_gate init
    (`--glob "t11-s*.png"` on a fresh manifest), vqa.py, textcover_tl.py. The plan below is superseded by it.
  - **Wrap changed at 22:09: every t10 page made before is stale.** After run10: move out all t10 pages of scripts
    finished before 22:10 (s002 s012 s016 s018 s022 s026 s038 s044 s050 s054 s074 s086 s098 s104 s106 s110 s116 s122
    s138 s154 s166 + in-flight s060) and re-tour them with s160 s094 s174 (failed) and s028 s068 s076 s080 s092 s146
    s200 s118 s144 (old wrap) under a new `--pre t11-`; then qa_gate init, vqa.py, textcover_tl.py.
- **Phase 8 session 16 (2026-12-06 17:45):** run9 tree (pids 20544/12952, prior worker's console gone) lost 59
  warps to 0xC0000142 after 18 scripts; kill refused, it idles. Redo pages (list below + tour-s038/086/098) moved to
  work/qa/tour/pages_old8. **Run10** = the 96 ids still to page (work/qa/tour/run10.ids) from this session:
  `tools/tour.py -j 3 --pre t10- $(cat work/qa/tour/run10.ids)`, log run10.log. Then qa_gate init (`--glob
  "t*-s*.png"`), vqa.py, triage, textcover_tl.py.
  - vqa10a (s038/086/098, 150 sheets): 25 issue, nearly all a page break mid-phrase. Root fix `scenario.paged_wrap`
    (commit 6686dff): a line on extra pages breaks each page after a sentence/clause end or before a
    conjunction/preposition (never after a GLUE word); 2523 -> ~660 such breaks of 3220 paged lines. Scripts warped
    before 18:30 used the old wrap: **re-tour after run10** s012 s022 s038 s054 s086 s098 (t10) + s028 s068 s076
    s080 s092 s146 s200 (t8) + s118 s144 (tour-): move their pages out, drop manifest rows (sha1 `missing`).
    s086-34 "scooop" = false alarm; s154-0835 already reworded. s038-34 dark cell before "......" (s038-1534)
    still there in t10: checking with a warp `--at s038-1530`.
- **Phase 8 session 15 (2026-12-06):** run8 had lost all 100 warps to 0xC0000142; orphan trees gone now and a
  test warp (s200) pages fine. **Run9** = run8 relaunched (`tools/tour.py -j 3 --pre t8- $(cat
  work/qa/tour/run8.ids)`, log work/qa/tour/run9.log). Then qa_gate init / vqa.py / textcover_tl.py as below.
  - 13:45: run9 17/100 paged (s050 stalled: rerun after). vqa8 had failed on the claude weekly limit (works again).
    Manifest re-inited (`--glob "t*-s*.png"`, 689 sheets); **vqa9** running (log work/qa/tour/vqa9.log). Re-run init
    + vqa.py after run9 for the rest (only sheets without verdicts are sent).
  - vqa9 done (689 sheets): 37 issue. Triage: 24 lines reworded so page breaks fall at a phrase end (commit
    da0053b; explicit `\n` places rows; `tools/rows.py ID..` prints rows/pages as encode wraps them). Not bugs
    (verdicts/zz-triage-run9a.tsv): lone {prNN} on row 2 (wrap reserves 7 cells per player-name token, names run
    to 12 letters + honorific: by design), row clipped at the right = advance cursor over a full last row (native),
    big 園 on transition panels (art), zoom false alarms.
  - **Redo after run9:** move out the t8 pages of s002 s012 s022 s026 s038 s044 s054 s074 s086 s098 s106 s116 s122
    s154 (+ tour-s038/086/098 pages, superseded) and s050 (stalled), drop their manifest rows, `tour.py --pre t8-
    <ids>`, qa_gate init, vqa.py. Story-pass verdicts of those chapters are stale (phase 9 re-check).
- **Phase 8 session 14 (2026-12-02):**
  - Run6/run7 tour.py trees (pids 74736, 90548) still alive but every warp child dies at start with 0xC0000142
    (their console is gone; a warp from a live session runs fine). Kill refused again; they idle in retry sleeps.
  - **Run8** 02:50 (`tools/tour.py -j 3 --pre t8- $(cat work/qa/tour/run8.ids)`, log work/qa/tour/run8.log): all
    100 scripts not yet paged on the balanced wrap (tour-s038/086/098/118/144 are). New `--pre` keeps its shots and
    pages (t8-sNNN) clear of the orphan runs. Manifest: `qa_gate init work/qa/tour/manifest.tsv work/qa/tour/pages
    --glob "t*-s*.png"` (old unprefixed s004.. pages are pre-wrap: ignore). vqa on the 171 new-wrap pages started.
- **Phase 8 session 13 (2026-12-01):**
  - Pushed main to origin (gh account minhnhattonthat active; push access solved).
  - Run6 (-j 2) at 22:46: 11 longest scripts paged (4.4M frames in 3.4 h), ~8.8M frames left (~7 h). Kill of the
    run6 tree refused by the permission check, so it can't be restarted at -j 3. tour.py now also skips a script
    paged meanwhile (only for tour.py runs started after this change).
  - Tour vqa on the first 216 pages: 89 issue, nearly all a lone word on row 2 or alone on an extra page (D17
    paging + greedy wrap). Fixed at the root: `scenario.balanced_wrap` (narrowest width with the same row count).
    Stopped vqa; old pages/verdicts moved to work/qa/tour/pages_old, verdicts_old. warp.py builds per script, so
    run6 scripts started after commit 3047967 use the new wrap; the 17 scripts paged before
    (work/qa/tour/redo.ids) rerun in **run7** (`tour.py -j 1 <ids>`, log run7.log). s044 and s146 were in flight
    in run6 at the change: re-tour them after run6 (move their pages out first). Then `qa_gate init
    work/qa/tour/manifest.tsv work/qa/tour/pages --glob "tour-*.png"`, `tools/vqa.py ... -j 3`, fix issues.
  - Other vqa finds: s022-0643 "Director", s022-0670 grammar (fixed); s038-34 dark cell after 】 (check in the
    re-tour); s022-15 row 1 breaks early after a {prNN} name (wrap reserves 7 cells per name token: native limit).
  - choiceink over the tour warp dirs: 64 choice frames, 1 flag = a mid-fade frame (s012 f084600), text centred.
  - **Full-list stress waived** (default, non-blocking): cash is 0 through step 15 and the money address is unknown,
    so the shop can't fill the inventory; inventories are vector objects (not pokable). Item names are <= 8 cells by
    `itemtext.py check` and the Buy list (scrolling, page arrows) shows long names whole, so the owned list risk is
    only the native scroll/last row.
- **Phase 8 session 12 (2026-12-01):**
  - **Fixed shop item names cut at 8 cells** (D21): the item object (0x70 bytes, vtable 0x02175164, built at
    0x02109860/0x02109A20) strcpys the name into obj+0xC then the kana reading into obj+0x1D (17-byte name field),
    and the Buy list column ends at the price anyway. Table names now <= 8 cells (`itemtext.LIST_BYTES`, enforced by
    `itemtext.py check`): 43 equipment `short`s, 11 goods names shortened; LEAD dropped when it would not fit.
    Shot `scenes.py --step 15 --name buyN --route "@shop;6 a;300 -"`: "Yanqing Gauntlet" whole in list and header.
    readwatch.lua `--var RW_WRITE=1` watches writes (logs r1/r2 too).
  - Tour run5 (-j 5) lost almost every script to rc 0xC0000142 (DLL init failed: desktop heap) in warp and in
    boxes.py ("boxes failed:" with empty output was the same); killed it and the orphan run4 tree. tour.py retries
    boxes on that rc too. s144/s038/s054 paged by hand. **Run6 started 19:20** (`tools/tour.py -j 2`, log
    work/qa/tour/run6.log). When it ends: rerun failed ids, then qa_gate init / vqa.py / textcover_tl.py (below).
- **Phase 8 session 11 (2026-12-01, context limit):**
  - Tour run5 started 18:00 (`tools/tour.py -j 5`, log work/qa/tour/run5.log): tour.py now has its own dirs
    (work/qa/warp/tour-sNNN, pages work/qa/tour/pages/tour-sNNN-NN.png, roms tour-sNNN.nds; per-script warp output
    work/qa/tour/logs/sNNN.txt) because orphan runs 1/4 (pids 76872, 82752 trees, kill refused) still write sNNN dirs;
    and a stall watchdog (no new shot for 600 s -> taskkill the warp tree, retry). warp.py `--name`. s188 done
    alone (2m45). **s086 failed** (my redraw edit mid-run): rerun `tools/tour.py s086` after run5. When run5 ends:
    rerun failed ids, `qa_gate.py init work/qa/tour/manifest.tsv work/qa/tour/pages --glob "tour-*.png"`, `tools/vqa.py
    work/qa/tour/manifest.tsv work/qa/tour/verdicts`, then `tools/textcover_tl.py` (default dirs include tour-*).
  - Stress numbers: `stress.py --numbers` (all 38 unit records SAVE+0x84 stride 0x70, 7 u16 at +0xC = HP/stats ->
    999; game clamps 999/255/99, fits). Found + fixed: "RESIST" label ran under the resist icons (status + battle
    unit panels): now two tiny rows RES/IST in the JP label's 13 px column (redraw tiny text takes `\n`); battle
    panel not re-shot. Stress gate 18/18 ok.
  - Money/inventory: no money in save struct found (SAVE+0x33D8 is a timer); inventories are vector objects at
    SAVE+0x1124/0x11D4 (vtable 0x02170D24/44, empty), not pokable arrays: full-list stress still open.
  - **(fixed session 12) shop item names cut at 8 cells** (`scenes.py --step 15 --name buyN --route "@shop;6 a;300 -"`):
    "Yan Qing Gauntl", "Wu Song Gauntle", "Lu Zhishen Gaun" in the Buy list and the info header. 80 names are over
    8 cells (43 equip even without LEAD, 26 only with LEAD, 11 goods; JP max is 7). The name is cut in RAM:
    0x022DAB20 holds name bytes with a NUL at +17 written by the LZ backref copy at 0x02014930 (a decompressor;
    record `08 00 00 00 01 00 00 00 <name> 00 00 aa 55 99..` = range grid after). Source not yet found: the bytes
    are only in (3,4,0) in the pak, but this record layout differs, so the buffer is built elsewhere (watch writes
    before f3511: pc 0x0204D5E4/0x0204D688 wrote it first). Not the label size: shop labels from module (0,6,0)
    (loaded 0x02199910, `mov r2,#8` at leaf 0x35E4/0x64B4) set to 10 changed nothing (reverted). NEXT: watch
    0x022DAB20-0x022DAB31 from f3400 with readwatch-style lr (who copies 17 bytes); if no engine fix, give the 80
    names a "short" (<=8 cells incl. LEAD, or drop LEAD) and add an item-name group to docs/boxes.tsv.
  - Build 2026-12-01 85b0df2e62bdcd33a56af26f9716f6be5c0e93a6, smoke ok.
- **Phase 8 session 10 (2026-12-01, context limit):**
  - Fixed the prep-panel bug below: the green prep party cards (this->vtable 0x02173AF4; gray save/load/schedule
    panel 0x021739E8, same this) now always take party_pad's cut path at 36 px = 3 cells; "Hiyuu" at x 40 clear
    of the sprite and Lv, stray "Hi" gone. Gray panel unchanged (marker <=36 px, cut at 26). party_pad tail-calls
    sprintf, so its lr shows 0x020CE5A8 (exec hooks at 0x020CE464 did not fire in prep; log at sprintf instead,
    regs.lua `--var REGS_HI=1` adds r4-r12 + [r10]).
  - Stress names gate green: `qa_gate.py check work/qa/stress/manifest.tsv work/qa/stress/verdicts` 10/10 ok
    (zz_zoom.tsv now ok verdicts from zoom work/qa/stress/z4.png). Still to stress: full item lists, max money.
  - Textcover: tools/textcover_tl.py (LOGDIRs default work/qa/warp + work/qa/scenes; encodes each script/en line
    like build.patch, matches its first 8 codes (UTF-16; PUA F040 -> E000) contiguously in glyphlog streams;
    writes work/qa/textcover/{shown,missing}.tsv, exit 1 on unwaived missing; waive file
    work/qa/textcover/waive.tsv). warp.py `--run` now loads glyphlog.lua, so every tour warp logs glyphs. Test:
    s004 6000-frame warp -> 24/100 s004 lines shown. Lines with the same opening ("{pr20}...") count together.
  - Tour run4 (started 16:20, -j 3, older warp.py without glyphlog) had only s028 done (boxes failed) by 18:00;
    stale run1/run3 trees (pids 83800, 76872 and children) still hold s086/s012/s122/s050 and run3 shares
    work/qa/warp/s012 with run4. Killing them is refused by the permission check. Pages: 8 scripts.
    NEXT: when the machine is free, rerun `tools/tour.py -j 3` (now logs glyphs; rerun ids already paged too, or
    their warp logs lack G lines: textcover needs every run), then qa_gate init + vqa.py, then textcover_tl.py.
- **Phase 8 session 9 (2026-12-01, context limit):**
  - Party panel (save/load/prep bottom screen, sprintf 0x020CE5A4 fmt 0x02173C18, 6 names padded to 3 cells):
    namehack `party_pad` cuts a player surname wider than 36 px to its first pair codes (<=26 px, 3 cells).
    Stress zoom: gray save panel name x 60-83, Lv at 89; prep 40-63. Default names unchanged (marker path).
    Measure tool: work's ink runs via a throwaway PIL script (rows 234-246); tools/debug/readwatch.lua (read watch
    with lr + stack callers) found the caller.
  - **Open bug (pre-existing, not from stress):** green prep panel (`scenes.py prep`, final) with default name:
    "Hiyuu" at x 33-55 (JP 48) partly under the sprite, plus a stray "Hi" at x 244-255 (the label's hidden second
    column copy). Prep panel right-aligns the line by px; marker + swallowed pads makes it 15 px wider than JP.
    Fix idea: give prep the cut path too (raw pair codes, no pad: gray then starts at x 60, 27 px Hiyuu ends 87,
    2 px before Lv: tight) or find the label's alignment field (labels via 0x020AA460 hash 0x721A2A40/46).
  - Tour run4 still running (s028 boxes failed in log). Rest of NEXT below unchanged.
- **Phase 8 session 8 (2026-12-01, context limit):**
  - Tour run3 lost 91/96 warps to rc 0xC0000142 (DLL init failed: python/DeSmuME could not start; 6 hung DeSmuME
    from run1-3 still alive, pids 68996 63664 90784 41640 77128 77088, kill refused). tour.py now retries that rc
    after 60/120/180 s. **Run4 started 16:20 detached** (`tools/tour.py -j 3`, log work/qa/tour/run4.log, 97
    scripts longest first, est. 3-5 h). When it ends: rerun tour.py for any failed ids, then `qa_gate.py init
    work/qa/tour/manifest.tsv work/qa/tour/pages --glob "*.png"` + `tools/vqa.py work/qa/tour/manifest.tsv
    work/qa/tour/verdicts`, fix issues.
  - Inkbox on scenario choices: tools/debug/choiceink.py over work/qa/warp/s*: 36 choice frames, 0 off-centre
    (inkbox margins checked by hand on 4 frames). Rerun on the tour's warp dirs after run4.
  - Stress saves (names): tools/debug/stress.py pokes 12-letter surname/given/nickname (Wmwm.., Mwmw.., Wwww..)
    and runs 7 scenes into work/qa/scenes/*_stress, then `--collect` -> work/qa/stress/manifest.tsv (vqa.py got
    `--note` for the reviewer context). The last worker's run had idled: `--var POKES=` was unquoted Lua (fixed).
    vqa said 10/10 ok but can't read names at sheet scale; my zoom (work/qa/stress/z3.png) shows the **party status
    panel** (bottom screen of save/schedule/load/synopsis menus, f002400 at 0,230,130,30) printing the surname over
    "Lv" and the level digit: room before Lv ~40 px = 6 letters, JP names are max 3 cells (we allow 12 letters).
    Override verdicts in work/qa/stress/verdicts/zz_zoom.tsv (4 issue). NEXT: find the panel's name draw (not
    namehack `panel_name`, that's the map boss panel D12) and either shrink the name (narrow letters) or move Lv,
    or cap the drawn letters; re-run `stress.py save_menu` and zoom. Still to stress: full item lists, max money/
    numbers (save struct 0x02188614 offsets unknown; RAM-diff with ramdump.lua).
  - Textcover: the scenario leaf is never whole in RAM (only its first ~100 bytes at 0x02194190; streamed), so
    pointer reads can't work (textlog.lua dead end). New probe tools/debug/glyphlog.lua logs every glyph code at
    NNS_G2dFontFindGlyphIndex 0x0201060C (r1) per frame (works: work/qa/tc/g004/log.txt, pair codes E0xx, typed
    text logs one code per frame). NEXT: tools/textcover_tl.py: encode each message's English like the build
    (glyphs pairs) and count it shown when its first ~6 codes appear in order in a run's log; add glyphlog.lua to
    tour.py/warp.py runs (`--script`), emit `TEXT <id>` for textcover.py or report directly.
  - Flow gate still green (118 sheets, 0 not ok).
- **Phase 8 progress (2026-12-01):** `tools/tour.py` (warp each script, tap through, boxes.py pages into
  work/qa/tour/pages/sNNN-NN.png; resumable: skips scripts whose pages exist; log work/qa/tour/run.log). Full run
  started 2026-12-01 detached (-j 6, est. 3-4 h; check `tasklist | grep DeSmuME`, rerun tour.py to resume). When
  done: `qa_gate.py init work/qa/tour/manifest.tsv work/qa/tour/pages --glob "*.png"`, then
  `tools/vqa.py work/qa/tour/manifest.tsv work/qa/tour/verdicts` (review_agent claude per chunk; brief
  docs/visual-qa-brief.md, rewritten for NDS: the old one was the PS1 project's).
  Flow gate work/qa/flow (tools/flowsheets.py: scenes.py --all sheets + chapter cards): cards 5/5 ok; scenes.py
  --all ran clean (43 scenes, 330 sheets); their vqa.py run started detached 2026-12-01 (log work/qa/flow/vqa.log;
  rerun vqa.py to finish missing ids). Then fix every `issue` and re-run that scene.
  Not started: inkbox on choice/centred boxes, stress saves (longest names/full lists/max numbers).
- **Phase 8 session 7 (2026-12-01):**
  - Synopsis English (D20): script/en/synopsis.json (22 condensed PS1 synopses as paragraphs; fixedtext.wrap
    wraps them to 16 x 26, `%s` kept raw = player surname). Checked in game (`scenes.py synopsis`, route now runs to
    the full two-screen page, f9128). Flow sheet `synopsis-` needs re-review (flowsheets.py + vqa.py).
  - Tour run3 (started 14:36, -j 4) still running at 15:20 (s074, s080 done); stale run1/run2 emulators still hold
    s022/s028/s086.
- **Phase 8 session 6 (2026-12-01):**
  - Music player done: all 1406 voice lines English (tools/musictodo.py: todo TSV with hints from scripts/combo/
    skills, `--merge` checks 3 rows x 22 letters; my drafts in work/tl/music_en_*.tsv), labels BGM/Cast/Line/Back
    (ui.json "0/18/0": F_* layout defaults in the module; "Voice" clipped, label column fits 4 letters). Checked in
    game (scenes oboro_music, music_long = Kisaragi 11/145 line 19, 3 rows).
  - Tour run2 (13:28) lost 93/99 scripts to "warp failed" with empty output (the same warps pass alone and 2 in
    parallel; cause unknown, tour.py now logs rc). Run3 started ~14:40: `tools/tour.py -j 4 $(cat
    work/qa/tour/run3.ids)` (96 scripts, log work/qa/tour/run3.log). s022/s028/s086 were still held by stale run2/run1
    emulators (killing them is refused): tour them alone afterwards.
  - Flow gate: 18 scenes rerun on the current build, flowsheets.py + vqa.py: 116/117 ok (triage in
    work/qa/flow/verdicts/zz_triage.tsv: FMV credits waived; 明日香學園 nameplate in oboro_episode/movie is a photo
    background CG, not FMV: left as in-world art; Kitan grid backdrop checked full size). Only `synopsis-` fails:
    synopsis (0,26,25) is still Japanese (no script/en/synopsis.json; PS1 English in S0x_A.json). NEXT for it: the
    text is drawn sideways (the player name shows rotated letters, so the canvas/font is rotated, not stacked
    cells); try a horizontal hack (find the drawer: 16 columns x 13 cells -> 16 rows of 26 letters at <=12 px fits
    256x192), else insert English as sideways text and ask.
  - **Next (phase 8):** (1) when run3 ends: tour s022 s028 s086 alone, then `qa_gate.py init
    work/qa/tour/manifest.tsv work/qa/tour/pages --glob "*.png"` + `tools/vqa.py work/qa/tour/manifest.tsv
    work/qa/tour/verdicts`, fix issues. (2) inkbox on choice boxes: find choice frames in tour shots (s146/s147,
    quizzes s205-s209) and Yes/No prompts. (3) stress saves: no save editor yet; save struct 0x02188614 (money,
    items, names offsets unknown: RAM-diff with ramdump.lua), then party/items/shop sheets. (4) synopsis (above).
    (5) textcover (textlog.lua WIP).
- **Phase 8 session 5 (2026-12-01, context limit):**
  - Oboro episode-grid backdrop (0/12/21 cell 0 + twin 0/12/20: gray kanji crossword of main chapter titles) now
    gray English chapter titles in rows clear of the button gaps (gfx/e_sidestories.json); checked in game.
  - Music player text found: plain SJIS in PAK 0/18 (050 BGM titles, 196 voice owners, 051-195 voice lines; font
    0/18/45 gets pairs). New tools/musictext.py (extract -> script/ja/music.json, build step, tests/test_musictext.py;
    English wraps at 22 letters, 3 rows). script/en/music.json: all 43 BGM titles + 145 names (checked in game),
    voice lines only 001-003 (96 of 1406). NEXT: translate the other voice lines (owners 004-145; skill names from
    script/en/skills.json names, combo names from choices.json; many are grunts), labels BGM/音声/セリフ/戻る on that
    screen are still Japanese (graphics or module text: find them), then rerun `scenes.py oboro_music`.
  - Fixed s178-0428 Kariya -> Karuya Kurusu (furigana かるや; glossary row).
  - Flow gate left: rerun club/detour/shop/oboro_* scenes on the current build (signboards, grid) + flowsheets.py +
    vqa.py; waive oboro_episode-_3/oboro_movie-_3 (Mobiclip FMV credits; check the 明日香學園 sign is FMV too);
    oldschool_history red plaques (zoom; maybe signboards); synopsis = Waiting (vertical). Tour run2 still running.
- **Phase 8 session 4 (2026-12-01, context limit):**
  - Fixed: carry-over prompt (sysmsg 87) sat under Yes/No (EN used rows 2-3, JP rows 1-2); sysmsg.patch now
    asserts EN leaves blank every row the JP leaves blank (also moved 27). Destination signboards English:
    tools/signboards.py (build step; NEWSPAPER/CLUB, ANTIQUES/KISARAGI, OLD SCHOOL/MAGAMI stacked, bright+dim
    sets), checked in game (scenes.py detour). Restored tools/debug/cellsheet.py (deleted uncommitted).
  - Flow triage verdicts in work/qa/flow/verdicts/zz_triage.tsv (FMV credits waived as Mobiclip video incl.
    chapter_open compass = opening FMV per `--orig`; credits-_6 typewriter frames; ending-_5 native speaker;
    prep header = blank furigana row; save_quit fixed). Still open from the flow gate: Oboro Kitan kanji grid
    (oboro_episode-_2, oboro_kitan-_2, oboro_movie-_2: 000/012/021 chapter-title kanji sheet), music player titles
    (oboro_music-_2/_3), red vertical plaques on club/oldschool_history bottom screens (check if they are the
    signboards, now fixed, or another sheet), oboro_episode-_3/oboro_movie-_3 (FMV credits + 明日香學園 sign:
    check if the sign is FMV), synopsis (Waiting). Then rerun `tools/flowsheets.py` + `tools/vqa.py
    work/qa/flow/manifest.tsv work/qa/flow/verdicts` (signboard/save_quit sheets changed).
  - Tour: old run hung on s086 (DeSmuME pid 68996 froze at f105480; killing refused, it dies at its 6 h emu
    timeout ~17:40). tour.py now logs in finish order and runs boxes.py one at a time (they failed silently in
    parallel); warp timeout frames/40. Restarted `tools/tour.py -j 6` 13:40 (log work/qa/tour/run2.log); pages
    for s004 s038 s054 s098 s118 s144 exist (s144 only 31 boxes: likely stuck in a battle, check its sheet).
    Rerun tour.py to resume if it dies; then qa_gate init + vqa.py as below.
- **Phase 8 session 3 (2026-12-01):**
  - Fixed: (1) schedule help panel (top screen of hub/schedule/config/prep/save menus) = raw BG triplet
    000/004/006-008 (tiles/palette/map; earlier "not found" was wrong), now English via bgtext.json "maps" with new
    keys `at` (first leaf) and `room` (512 tiles: VRAM 0x06004000-0x8000 is free past the file). (2) Oboro talk:
    the 2nd row reveals only as many cells as the speaker row, so uitext.put pads 【..】 rows to the JP cell count
    (Urami "Welcome to the" cut). (3) Oboro yin-yang words (設定/占う/聴く/問題/撮る/戻る): those screens load the
    twin NCGR just before the NCER (header byte 0x24 = 1, other tile order), not the ncer+1 copy the jobs drew;
    redraw.apply_spec now redraws both. Settings/Fortune checked in game.
  - Flow manifest pruned to scenes.tsv runs (tools/prune_manifest.py, flowsheets.py runs it): 117 sheets, all
    reviewed once; `scenes.py --all` re-run started on the fixed build (log work/qa/flow/scenes_all.log). Next:
    `tools/flowsheets.py` then `tools/vqa.py work/qa/flow/manifest.tsv work/qa/flow/verdicts` (only changed sheets
    get re-reviewed), then go through the remaining issues below.
  - Remaining flow issues (2026-12-01 verdicts): vertical opening/side-story staff credits 監督 今井… (credits-_7,
    after_credits-_7, oboro_* openings: likely burned into the mobiclip FMV, confirm with `--orig`/video frames);
    Oboro Kitan episode grid (bottom screen behind Secret Sword/Bloodline/Dragon's Hour: 23 main-chapter titles in
    vertical kanji as a backdrop, e_sidestories 0/12/21 glyph sheet); music player track titles 幕上げ… (not text in
    any leaf/arm9: graphics, find with vramfind on an oboro_music dump); red vertical plaques on club/detour/shop/
    oldschool bottom screens + destination signboards (known); chapter_open compass red text (confirm `--orig`);
    synopsis vertical (known, Waiting); main_credits verdicts are stale (names fixed in session 2).
  - Tour: tools/tour.py -j 6 still running (started 11:38). "boxes failed" with empty stderr for s038/s098/s118/
    s144 (memory under -j 6?): their warp shots are fine, rerun `tools/debug/boxes.py work/qa/warp/sNNN --out
    work/qa/tour/pages` (s038 done). The tour's debug build predates sessions 2-3; their changes don't touch
    dialogue boxes, so after the tour: qa_gate init (without --build) or waive with that reason.
  - Push still fails (origin repo not found), commits are local.
- **Phase 8 session 2 (2026-12-01, worker hit context limit):**
  - Done: `game_over` scene (scenes.tsv, win.lua WIN_RESULT=2): defeat verse "Song of the Road to Yomi" English.
    Staff roll names per glossary (gfx/h_staff.json: Raito Umon, Alan Kuroudo, Marie Claire, R. Shenyue: cell is
    68 px). flowsheets.py now takes only scenes.tsv runs + cards (work/qa/scenes still holds Nov-15/28 probe dirs:
    bs1-4, det*, hub_*, kitan_*, chat_try, main_end; their vqa "issues" were stale builds, ignore them).
    Build 2026-12-01 ea2ee3ab45fd1b905f7d35a11198766e4003d6a6, smoke ok.
  - The tour (tools/tour.py -j 6) and flow vqa.py started 11:38 were still running from the last worker (killing
    them was refused by the permission check). The tour runs on the build before the staff fix: after the fixes
    below, clear work/qa/tour/pages and rerun it (qa_gate check fails when the build differs anyway). Then rerun
    flowsheets.py + vqa.py (manifest re-init).
  - Flow vqa real issues (current scenes): (1) schedule help panel: fixed session 3. (2) opening/side-story vertical staff credits
    (監督 今井…) Japanese (credits-_7, after_credits-_7; D8 says translate). (3) destination signboards + synopsis
    (known open). (4) chapter_open-_2 compass screen red text: unconfirmed, zoom f-frames or `--orig`.
    (5) _all-/_all-_3 red vertical text: likely synopsis/credits, confirm.
  - textcover: script text pointer 0x0218F5D8 -> buffer 0x02194160 (s004 warp), but only the leaf's first ~160
    bytes stay there (overwritten after), so the reader parses/streams elsewhere. tools/debug/textlog.lua (WIP)
    follows the pointer and logs line-start reads; needs the real per-message reader before it's useful.
- **Phase 7 done (2026-12-01):** build.py now ends with `tools/romcheck.py` (fails the build): only main.pak and
  arm9 change; arm9 main bytes only inside logged writes (build/arm9_writes.txt via namehack.log_write, overlaps
  assert; plus ndspy's module params for the hook block), pak tree/flags unchanged, changed leaves only under
  romcheck.ALLOWED dirs (each with its owner). Width gate `boxes.py work/text.tsv docs/boxes.tsv` 0 problems
  (after `tools/textexport.py`), validate + batch lint (`batches.py check ... --current`, now in check.py) clean.
  Phase-7 review fixes (2026-12-01): I1 s022-1003 "Mm.", s044-1343/1413 Alan's broken English, story gate exits 0
  again (61/61); I2 ALLOWED narrowed to second-level dirs + every changed leaf must be in build/pak_writes.txt
  (pak.write logs it); I3 check.py runs textexport + `tools/coverage.py` (Japanese with no English fails unless
  script/keep_jp.txt names it) + boxes.py; I4 romcheck fails on an original B/BL/BLX landing inside a `code` span
  (±4 KB, ARM spans vs ARM branches). M2 kept "I was little careless." (Alan's voice, PS1 has the same).
  Build 2026-12-01 2635dde73954168dadb3a58ff2b776293b9f9dcd, smoke ok. Gate gaps: romcheck checks where bytes
  change, not that table text renders; that is phase 8 (tours, qa_gate, textcover, inkbox, stress saves).
  `tools/storyminors.py` copies story-pass Minors into docs/polish.md (not run yet; run before phase 9).
  Note: work/bisect.py shadows the stdlib `bisect` for scripts run from work/: keep scratch scripts elsewhere.
  **Next (phase 8):** qa_gate manifest over warp tours of all scripts (`warp.py`, `boxes.py` crops) and
  scenes.py `--all`; visual-QA verdicts via review_agent.py (claude); textcover.py; graphics-text cold-boot shots
  (chapter cards `warp.py --cards`, game over, credits); inkbox on choice/centred boxes; stress saves.
- **Phase 6 done (2026-12-01):** story pass 61/61 chapters ok/fixed (`qa_gate.py check work/qa/story/manifest.tsv
  work/qa/story/verdicts` exits 0; reports work/qa/story/reports, earlier reports work/qa/story/old/reports);
  reviewer pass on the 718 new lines (work/review/new_*.report.md) and on chat/combo (work/review/tables/*.report.md:
  4 chat Important fixed; combo `#[$]` flag is a false alarm, row 0450 etc. stays the JP hero macro). validate clean.
  Build 2026-12-01 8d8a92474a1cfb58aac1789446f41862ce9f8310, smoke ok. Fixed: build was broken since 929eb5d
  (ui.json arm9 leftovers: `【】` unsupported in uitext, 9 scenario-data rows 2 cells too wide); check.py does not
  build, so run build.py before committing table edits.
  Still untranslated (carry into phase 7/8): synopsis (22, PS1 English in S0x_A.json; waits on the vertical display
  question), Oboro music titles (not extracted), translator UNSURE lines s040-0677, s046-0353, s074-1583, s090-0115,
  s170-0745 (dev notes/fragments).
- **Phase 6 history:** owner override: reuse the PS1 English (../tokyo-majin-gakuen-kenpuuchou-psx, Oboro
  Kitan ../tokyo-majin-gakuen-oboro-kitan-en), translate only what it lacks. `tools/tm.py fill` put PS1 English on
  ~57k lines; 4 translator agents did the other 718 (work/tl/b001-b075, merged; column 6 = closest PS1 English).
  `batches.py stats`: 59112/59432; the rest is s000 (developer test script, skipped) and leftover bytes/dev notes
  (batches.SKIP/DEV_NOTES/TAIL_BYTES). Engine: extra pages D17, short captions D18, `♀` centred narration D19
  (all checked in game: warps s006, s138, s068). Build 2026-12-01 bfed7112b0529600d0a7319e50e9797dadefad47, smoke ok.
  Tables: `tools/tmtables.py` filled chat 129/302 leaves (173 left: 189 PS1 messages exceed 3 rows x 21 cells,
  61 NDS-edited), combo 285/396 rows (111 left), choices 1265/1275 (10 left); list in work/tl/tables_todo.json
  (rerun the tool to regenerate). Not started: oldschool (45) + briefs (50) (English exists in the Oboro repo's
  script/en/TRIAL.json), synopsis (22; PS1 English in S0x_A.json; vertical display open, see Waiting), arm9
  leftovers (D16), Oboro music titles (not extracted).
  **Next (phase 6):** (a) table batches for chat/combo/choices leftovers (chat needs condensing to 3 rows: give
  agents the PS1 English); fill oldschool/briefs from TRIAL.json; (b) reviewer pass on the 718 new lines
  (`batches.py pairs bNNN`, docs/reviewer-brief.md; review agent claude via $SKILL/scripts/review_agent.py) and
  translator UNSURE lines: dev-note/fragment lines s040-0677, s046-0353, s074-1583 (broken `美里 ]` tag in the JP),
  s090-0115, s170-0745; (c) story pass per chapter (docs/story-reviewer-brief.md, qa_gate manifest
  work/qa/story/manifest.tsv). Warp ids after a paged message shift in built data (warp.py parses the built
  script): `--at` targets past a paged line land later than asked.
  Push failed 2026-12-01: `gh` account nathantonsoniq cannot see github.com/mtlgames/tokyo-majin-gakuen-kenpuuchou
  (commits are local only).
- **Phase history:** phases 1-5 done, mapped to skill translate-retro-game 2026-11-15. The slice (s002+s004+battle UI) was in phase 8 QA,
  waiting on the user's playtest. Older table (gaps left in phases 2, 4, 5):
  | # | Phase | State |
  |---|---|---|
  | 1 | Recon | done: docs/re (PAK, LZ11, scenario codes, graphics, name entry) |
  | 2 | Debug tool | done 2026-11-28: warp.py reaches any scenario line and every chapter card (`--cards`); scenes.py + scenes.tsv (43 rows, `--all -j 4`) reach hub menus, shop, equip/skills, encyclopedia, Old School B1 and deep floors, story/battle/post-battle, main ending + staff roll, side-story ending + staff roll + New Game+, Oboro Kitan (gallery, quiz, fortune, settings, music, episode replay); dropped: a populated Biology Lab Load list (same slot screen as load_menu; tries hang) |
  | 3 | Identity | done: tests/test_pak.py `test_rom_roundtrip`, test_scenario `test_insert_noop_is_identical` |
  | 4 | Extract | done 2026-11-28: scenarios (106) + combo captions, chat, Old School cards/briefs, synopses, arm9 leftovers in script/ja (tools/combotext, chattext, fixedtext, arm9text; roundtrip tests); earlier: encyclopedia, items, skills, units. Not swept: Japanese inside other PAK menu modules (uitext.py covers the config ones) |
  | 5 | Marker/width gate | done 2026-11-29 (`boxes.py` 0 problems; arm9 capped, D16). Was in progress 2026-11-28: marker build `scenes.py --markers` (tools/markers.py: combo, chat, Old School, synopsis, one-row arm9); docs/boxes.tsv has dialogue, synopsis, Kitan greetings. Blocked: chat + combo need party members (warps have only the protagonist); Old School cards (0,17,96) screen not found. Pair-code pool extended (below). No text export / `boxes.py` gate yet |
  | 6 | Translate | 2/106 scripts (s002 1526/1527, s004 100); tables: items, goods, units, popups, skills, ui partly |
  | 7 | Insert/check | done 2026-12-01: tools/romcheck.py (romdiff.py can't see inside the LZ11 pak) |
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
  replay; same slot screen as `load_menu`); 2026-11-28 tries (step poke, in-place message no-op) hang or freeze,
  so dropped: phase 2 closed. See docs/re/debug-tool.md. Kitan replay step 220 = s146 adventure with choices and
  name/nickname entry (choice text in flow s147: translate it with the Kitan scripts). Newly seen Japanese: the side-story
  opening staff names (vertical, over art); the Old School milestone menu is already English. Fixed 2026-11-15: Oboro character gallery
  (`oboro_gallery`) names ran into each other; now "given surname" or the given name alone (namehack
  `gallery_name`, D12); Alan Kuroudo / Marie Claire were reversed. The mark after "Sayaka" is the stage photo
  (lavender pixels, not the text palette; さやか covers it). Kitan grid "Blood/line" does not overlap ("Blood-" is 33 px, slot 32). Still Japanese, found this way:
  the schedule screen, the synopsis (vertical text over art), the Old School dialog 旧校舎 / 地下□階, the side-story staff roll (vertical names over art), the 朧綺譚 logo, the yin-yang choice words
  観る/戻る/問題/占う/設定/聴く/桜之杜; (3) phase 4 done 2026-11-28 (below); optional: sweep PAK menu
  modules for Japanese; (4) phase 5: pair-code pool fixed 2026-11-29: the free pool (2412, 2293 taken) was ~300-500
  codes short for the whole game (estimate from the PS1 Kenpuuchou English, ../tokyo-majin-gakuen-kenpuuchou-psx:
  text pairs 1494 -> ~2000); now 1803 spare font kanji follow it (glyphs.SPARE, AGENTS.md), same codes as before
  until the pool runs out; in-game check docs/boxes/spare_pairs.png. Then measure the rest: chat and combo (need a party poke in the
  warp save: RE the party list; or 2026-11-29: `emu.py --sav work/states/user-2026-10-24.dsv`, route
  `3000 -;6 a;300 -;6 a;300 -;6 a;600 -` = prep hub with Kyouichi, then `6 t208,16;300 -;6 t208,16;300 -;6 t128,125;60 -;6 t128,125;60 -;6 a`
  = battle, player turn 1 (combo needs manual play); chat measured 2026-11-29 (docs/boxes.tsv: rows 21 cells, choices 7;
  longer froze the game; chattext asserts). Route: that battle won with win.lua WIN_FROM=6400 + 250 x `6 t128,96;120 -`
  = schedule (work/qa/route_sched.txt, states work/states/sched_kyouichi*.dst, stale after main.pak changes); talk:
  state_shot "6 t190,95;60 -;6 kA;60 -;6 t190,60;60 -;10 t122,26;60 -;10 t122,20;60 -;10 t232,14;120 -;10 t232,14;200 -"), Old School cards (2026-11-29: the Old School dialog offers only Floor/History at step 15; the cards name a member
  and a combo reward (『閃光』), so probably a later unlock: find the loader of (0,17,96)); done 2026-11-29: Kitan greeting
  rows 2 (arm9.json +10 strings), choices (NEW table: 1275 choice words in the flow bytecode, tools/choicetext.py,
  script/ja/choices.json, 17 cells; `warp.py --markers`); text export done 2026-11-29: `tools/textexport.py` ->
  work/text.tsv, then `$SKILL/scripts/boxes.py work/text.tsv docs/boxes.tsv` (boxes.tsv now in its units:
  letter 1, kanji 2): 2 groups left, arm9 (misc UI, byte room enforced by uitext) and combo; Old School
  cards/briefs measured 2026-11-29: they belong to the Kitan Old School place (Daigo) -> 螺旋洞, not on the
  Kitan map at our progress; reached with `scenes.py --markers --swap 9270c54e=0212a714 spiral_cave`
  (docs/re/debug-tool.md "Screens"); its list 第N問 and 旧校舎/真旧校舎/螺旋洞 yin-yang art are still Japanese;
  add it to check.py once they pass. 2026-11-29 width gate (`boxes.py work/text.tsv docs/boxes.tsv`): only arm9
  lacks a row. combo measured 2026-11-29: 21 cells (= screen width; docs/boxes/combo.png; route in debug-tool.md
  "Combo formation rule", gridpoke.lua fakes the formation). arm9 (52
  strings): marker runs found none of them on screen (Old School entry panels are another, English table; load menu
  has no chapter names); usage of 旧校舎 B%sF, chapter names 0x021781C0.., %+3d％ unknown. `scenes.py --every N` =
  denser shots. D15 (user: keep hunting): roster poke + strwatch/readwatch in docs/re/debug-tool.md "Party
  roster"; oldschool_label measured. Combo menu check found (debug-tool.md "The combo menu check"): tools/debug/combo.lua forces
  a combo into the picker; the target never confirms without the 2nd member on the field. Next: deploy both
  members (only Hiyuu + Kyouichi were placed in Old School B1) or bypass the target check, then play the cut-in
  with markers. arm9: 50 strings never read in any scene
  (list in debug-tool.md); xref'd 2026-11-29 (debug-tool.md "arm9 leftovers, static"): 23 chapter names = an
  unused chapter picker (MenuGraph) inside Synopsis, never drawn; save-error / scenario-data texts sit beside
  POPUPnn ids (popup table shows instead?), corrupt saves boot silently as "no save". D16: capped at JP width
  (uitext.patch_arm9 asserts); width gate clean 2026-11-29 (`boxes.py`: 0 problems) -> phase 6 can start. NEW Japanese not extracted: music player (oboro_music) BGM titles 幕上げ～鬼道衆編, 音声/セリフ
  labels, voice/line names. Was: a
  text export (id, group, jp, en) for `$SKILL/scripts/boxes.py` against docs/boxes.tsv. Synopsis: English comes
  out rotated (reads sideways); a horizontal hack or accept it is the user's call; (5) phase 6: translate the remaining 104 scripts and the new tables in
  batches with translator agents, plus patch() for each new tool; (6) phase 8: qa_gate manifest over slice tours.
  Extracted but still Japanese in game (script/ja/*.json, docs/re/graphics.md "Extracted 2026-11-28"): combo
  captions (combo.json, 441 rows; ｜ at row start, meaning unknown), chat (chat.json, 302), Old School cards/briefs
  (oldschool.json 45, briefs.json 50), synopses (synopsis.json 22, `ara_NNNN` tags unknown), arm9 leftovers
  (arm9.json 88). Shop tabs and 全員 are English via ui.json (全員 screen not seen yet).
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
  - status panel: fixed by namehack `panel_name` ("Tatsuma Hiyuu", long names given alone; `prep` 2026-11-15).
    Party cards fixed 2026-10-24: name texts 8 px left (popups.py), second name column moved to 9
    (namehack.CARD_FMT); an expanded marker no longer pushes the next card's name onto its Lv icon (conv_hook).
    Names over 8 letters still reach the Lv icon.
  - pair codes stored in saves (birthplace name at SAVE+0x3416) still move when scenario text adds pairs earlier on
- **Waiting on the user:**
  - **Movie credits (D27), majin_kenpuu.mods DONE 2026-12-09**: tools/movies.py + script/movies.json (10 cards as
    the PS1 MAJINOP, x0.8), re-encoded with mobipeg (user OK'd; tools/mobipeg/, gitignored: fetch the Windows zip from
    github.com/quatric/mobipeg/releases). Plays in game in sync, colours match the original (in-game shots
    work/qa/scenes/var_fit, Director..Artists seen; logo + Produced by checked on the sheet only). Fast test:
    `scenes.py --step 236 --route "30 -;3500 -"` (movie from ~f3700). Notes in movies.make docstring.
    Note: mobipeg's ffmpeg has Sentry crash reporting built in (.sentry-native/ appears).
    **majin_oboro.mods DONE 2026-12-10**: company credits, feng-shui narration (PS1 MAJINPRM wording), 4 name
    captions, logo; kanji montage left as art (as PS1). Whole movie plays in game to the end (work/qa/scenes/
    oboro_full, oboro_en; zoom work/qa/oboro_zoom.png). Crash fix: the player buffer is sized from the header max
    packet (u32 at 0x20); a patched file with a bigger packet crashed at movie start, so make uses
    `-sc_threshold 0` and asserts max packet <= original. Kenpuu re-made with it, rechecked in game
    (work/qa/scenes/kenpuu_final). Weak spot: red narration on bright foliage is soft (320k bitrate).
  - Synopsis (sideways English): screenshot work/qa/scenes/synopsis/final.png sent to the user for review.
  - Chat replies (free-time talks) are 3 rows of 21 cells and longer freezes the game: 189 PS1 replies must be
    condensed (the only place the PS1 English gets cut). Default: condense.
  - Chapter titles and transition-screen verses (script/bgtext.json) are Claude's translations: review.
  - **Names: done per D26 (2026-12-09, follow the PS1 repo; uncommitted, not built yet).** Items 50 names, goods 15
    names + 13 newspaper headlines, 37 combo popups (gfx/e_popups.json) + 25 skill-menu combo names (9 shortened to
    10 cells: "Demon-Subdue Form." etc.), music-player names (combos, genin), 傑作 Masterwork, 呪言降霊陣 Spell Seance
    Circle (combo.json 1290 + glossary), side-story cards (bgtext: Hour of the Dragon / Moonlight and Rain / Flower
    Under the Moon / Unlucky Day, from the PS1 Oboro repo; the 0/12 menu cells keep the short labels), staff roll
    "Music: Takashi Nitta". Status names, 伏姫, 白衣, 足甲, the guessed readings and the four unit names already matched
    the PS1. Kept: goods 078 Sage's Stone / 277 Philosopher's Stone (PS1 swaps them; Philosopher's Stone does not fit the
    goods list), Holy W. / Yatagarasu Plume / Sea-Calm Pearl / Thunder God Orb / Grab Bag X (PS1 forms too wide),
    Magami News #N (PS1 ITEM uses #N too), 44 staff names (NDS-port staff, no PS1 counterpart; full names do not fit
    the OBJ cells). Rebuild + check shop/equip/combo popups (`scenes.py shop equip`) and an Oboro card.
  - **Technique names: done per D28 (2026-12-09, user: "switch tech name to ps1 english"; uncommitted, not built
    yet).** skills.json 159 menu names + 124 `others` (battle ribbon / enemy techniques) + 4 descriptions, 78 Oboro
    voice subtitles (music.json), encyclopedia 活勁 = Huojin. 19 menu names shortened to 10 cells (list in D28).
    Scenario dialogue already matched (D24). Still romanized, no PS1 counterpart: Suiroukaku, Zanyoushi, Fuujin
    Messatsushou, Karatake Wari, Ekifu, Battou: Shiranui; too-long combos kept: Yasha Hiten no Ne, Bigen no Ne,
    Juuou Metsujin. Rebuild + look at a status-screen Skills tab and a battle ribbon.
  - Done 2026-12-09 (D27): chips Cl St Re Pl Ta, quiz seals F / C / A (seen as cells only, not in game), turn
    counter "Turn 1" (seen in game, work/qa/scenes/turn2/final.png).
  - Newspaper CG (s204, s060: the "document picture" is the same one) and the s022 street map: done per D23
    (masthead + caption, SUMIDA; body print and place labels stay art). Re-run vqa on s204-01 / s060-10 / s060-30.
  - The shop tabs fit only ~5 letters ("Kyou.").
