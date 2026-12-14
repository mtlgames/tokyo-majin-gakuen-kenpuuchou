# Polish pass (deferred Minor findings)

Tick each line when fixed or ruled out. Release needs none unticked (phase 9).

## Line review of the 718 NDS-only lines (2026-12-01, work/review/new_N.report.md)
- [x] s022-0661, s022-0667, s044-0119, s118-1375: いまいち的を射んな = "doesn't quite hit the mark / get to the point" (doubt, not confusion)
- [x] s022-0912: "Oops, her way of talking rubbed off on me."
- [x] s022-1566: "Just another ordinary day..."
- [x] s050-1150: drop the repeated "(Demon Path)" gloss after Kidou
- [x] s050-0715: "W-Whatever! So what?"; s050-0634: "Geez, she's always in such a rush."; s050-0611: "that I leave for you all to judge." (lowercase only landed 2026-12-13); s050-0632: "I've gotta sweep the shrine grounds."
- [x] s044-1354: past tense "I was little careless." (Alan's broken English, as PS1 "I am little careless"; kept 2026-12-01 over the phase-7 review's grammar note); s038-0874: keep Kyouichi's childish ボク ("I promise I'll be good...")
- [x] s054-1388: 岩角《こいつ》 -> "this guy"; s068-0584 "With us, the Kidoushuu--"; s068-0561 "Here I come!!"; s068-0572 "darkness"; s062-0327/0328 あのお方 "the one I serve" (all in, 2026-12-13)
- [x] s080-1510: "besides, it looks like they've come back!"
- [x] s116-0192/0193, s116-0367, s116-1049: tense/doubling; s104-0732 plant-jumping ninja trope; s100-0207, s118-1203 "------" -> "--" (fixed; the two dash runs now keep the JP length "------" per D33, not "--")
- [x] s134-0011 "BOY" emphasis; s140-0106/0110 "Ears less keen than mine..."; s146-0222/0882 "Asuka Main Gate -- After School"; s134-0258 "nurse nee-chans" (landed 2026-12-13; s146 caption kept "Asuka Gate -- After School": "Asuka Main Gate" is 180+ px, caption box 168 px, D18)
- [x] s166-0121 "Kita Ward -- Kisaragi Antiques"; s160-0218 "Why didn't you say so?!"; s158-0273 "What impure souls."; s166-0805; s152-0135 (fixed; s166-0121 keeps the tight "--": spaced is 180 px, caption box 168 px)
- [x] s174-0032, s174-0073 "high-school idol", s178-0114, s178-0276, s210-0015, s210-0082, s210-0039 (fixed; s178-0114 SUPER in caps for 超《・》 per D33; s178-0276 keeps "This Tokyo" (この東京 motif, as s140-0109); s210-0039 keeps Sayo's "Ehehe")
- [x] Garbled / fragment JP lines (game data, never fixed in Japanese; no or partial English): s040-0677 `ドイン（京一・怒・夏）`, s046-0353 `尅I択`, s074-1583 `美里 ]`, s090-0115, s170-0745, s032-0576, s044-1353, s154-1463, s160-0778, s174-0297, s172-0125, s014-0088 `ｵゃ、ずらかるぜ`, s016-1153 `ｽし、みんなで行くとするか`, s162-0183 `れは、嬉しゅう御座います` (no English), s206-0118 `ｬ蒔・驚・制冬）両方`, s208-0090 `違い` (no English), and stray narration tails s002-1467 "...the 3rd floor.", s008-0574 "...let's do our best this year." (speakerless): needs an in-game check that none shows (warp `--at`); if one does, reuse the full line's English (s014-0088 "All right, let's scram.", s016-1153 "I'm getting hungry anyway, so let's all go.", s162-0183 = s162-0182) -- none shows, no text change (2026-12-13). All but s174-0297 (and s142-0129, below) start exactly at the script's first CR CR LF line: stale bytes from an older, longer save left after the real end (`_`, `inNNN`, or a labelled block's `wc_`); no label follows them that is not a duplicate of an earlier one. In game: s014 (warp `--at s014-0085`, work/qa/warp/frag_s014/log.txt) draws "Good grief..." at f2892, then the prep menu; the tail's "...let's scram." and its second Maria line never draw. s174-0297 `ｗ` is live (line 609, no wc): linear warp work/qa/warp/frag_s174lin, glyph log draws nothing between Kirishima's "......" (f4872-4902) and Kyouko's next box (f5051). s142-0129 `壬生` is the same case (tail after `in998`).

## Untranslated player-visible text carried past phase 6
- [x] Synopsis (22 entries, script/en/synopsis.json, condensed PS1 English, horizontal rows: D20)
- [x] Oboro Kitan music-player titles: not extracted yet (needs extraction/engine work) -- stale: extracted 2026-12-01 (tools/musictext.py, PAK 0/18/50, 43 titles, script/en/music.json). 2026-12-13: 38 titles now follow the PS1 Oboro repo's English (EXE.json; "Song" for 詠, Spiel, Oni Wail, Night Parade..); 9-cell field: Overture titles as "Kidoushuu / Majin / Gaiden Overture", "Night Blossom Walk", "Song of Lost Love", "Impermanence Hall", "Eternal Bonfire" kept; M39-M45 NDS-only, kept. All 43 checked in game: work/qa/scenes/music_bgm/bgm_rows.png (`--step 198 --route "@oboro_music;6 t40,21;30 -;6 t140,143|90 -*44"`)

## Chat / combo tables (2026-12-01, translator UNSUREs; tabletl.py batches)
- [x] combo 1451 大宇宙の名の下に = "In the name of the great universe": glossary has 大宇宙 = Oozora (sentai name); pick one (kept "great universe": the glossary's Oozora covers the names 大宇宙高校/学園/戦隊 only)
- [x] combo 0635/0636 repeat 陰陽師の兄ちゃん in Urami's cut-in (JP copy-paste?) (kept as the JP, D33)
- [x] chat choices cut to 7 cells: 015:c2, 029:c2, 060:c2, 062:c2, 117:c0, 137:c2, 141:c1, 181:c2, 201:c2; chat 087:c0 vs m1 order looks swapped in the JP (engine: wider choice cells froze the game, D9). Fixed 2026-12-13 (D37): the freeze was the choice centring loop ((14 - len) / 2 went negative, docs/re/chat.md); patched, and the choice box/bars/labels/touch rects are 64 px wider (12 cells). The 9 now full ("Are you OK, Aoi?", "I can't do karate", "I can't leave you alone" x2, "You're no junior of mine", "If I feel like it", "Love/courage/friendship", "I'm fine with you here", "I prefer Maizono"). 087 kept: the JP order reads fine (c0 "Of course" -> he sees he is too tense; c2 "Don't tense up" -> thanks). Cold boot: docs/boxes/chat_d37.png
- [x] D9 cuts: 189 chat messages condensed from the PS1 English to 3 rows (tools/tmtables.py; work/tl/tables_todo.json): try a 4th row / second page in the chat engine before release, else tick as ruled (engine work). Fixed 2026-12-13 (D37): chat messages have 4 rows (engine patch, docs/re/chat.md); all 188 PS1 messages that needed a 4th row (the 189 count had one non-match) restored in full (Fujisaki's laugh kept as the NDS has it in 4); merged via tabletl.py (work/tl/d37_chat.*). Cold boot: docs/boxes/chat_d37.png
- [x] D8/D9: 35 staff-roll names shortened to initial + family name (gfx/h_staff.json): fit full names (wider OBJ cells, narrower face) (graphics work). Fixed 2026-12-13 (D37): all 44 cut cells (38 names, 4 role labels, 2 song titles as their `full` text) full, same font; redraw.py grow/pack adds 16x16 OBJs on tiles freed by blank OBJs (NCGR sizes unchanged: a bigger NCGR garbled the next page in VRAM). Checked in game: work/qa/staff_full/
- [x] chat 213:m2 自信 pun; 230:m0 "Iwayama-sensei" (JP: 先生); 092:m0/m1, 106:m3 Urami lines shortened (230:m0 now "the doctor"; 213:m2 "Confidence is self-belief" keeps the pun's sense; 092/106 are D9 cuts, tracked in the D9 line above)

## Story pass 2026-12-13 (61 chapters, work/qa/story/reports/; fixed 2026-12-13)
Fixed as the reviewer suggested unless noted.
- [x] s166-0672, s166-0885 (Important) 狡いのね: "That's cowardly of you... Kisaragi-kun." sets up his "coward, just as you said" (0713, 0946/0948)
- [x] Tags misreading a call for attention (ねェ/なァ、{pr}。 "Right, X?" -> "Hey/Say, X."): s086-1448, s094-0486, s098-1567, s110-0421, s110-0467, s110-0519, s116-0306, s118-0161, s144-0070, s170-0164 ("Hey...")
- [x] Assent read as doubt or praise: うむ "Good." -> "Mm." s016-1101, s018-0852, s106-0120, s106-0204; えェ/そうね "Well..." -> "Yes..." / "You're right..." / "I suppose so..." s050-1332, s074-0523, s074-0736, s074-1195, s074-1355, s094-0672, s096-0062, s112-0545, s124-0308, s124-0325, s132-0029; …そうね "...I see." -> "...You're right." s016-0172/0186/0271/0593; そう… "That's right..." -> "I see..." s040-0209, s044-0512, s044-0644, s118-0902; うん "Okay." -> "Yeah." s050-0120, s082-0107, s110-0268, s174-0018, s174-0640; s022-1387 "Uh-huh..."; s040-0030 "Let's see..."; s018-0694 "...Let's see."; s122-1513/1578 "Of course..."
- [x] Glossary terms: nee-chan(s) for ネェちゃん/おねェちゃん s066-0164/0182/0187, s076-0202, s106-0198, s134-0258, and (same ruling, found by a game-wide scan) s022-0061, s170-0719; onee-sama s080-0286, s038-0042, s038-0757; "Head of the East" s106-1218 (and its twin s106-1280); "Bearer of the Evil Star" s112-0347, s114-0154, s114-0218, s144-1084; Sword Palm: Whirl s038-0860; Hisui school s164-0023; Kidou gloss dropped s068-0829; "the Master" s100-0234
- [x] Captions keep Ward (D33) where the 168 px box fits it, game-wide (56 captions; tight "X Ward--Y" as s166-0121 when spaced is too wide): incl. s040-0340, s054-0685, s110-0711
- [x] Dash runs keep the JP ― run length (D33), game-wide scan (JP runs of 5+ vs EN): 384 lines, incl. s042-0062, s086-0926/0951/1063/1090/1094, s122-0558/0610/0832, s144-1626/1662/1708, s158-0019/0188/0240/0253, s160-0600/0603, s166-0952/0954/0990/0998, s180-0278; s086-0570 (3-dash run) back to "--!!". Kept "--" for width: s144-0917, s144-1245, s144-1297 (name token + 6 dashes is wider than a row)
- [x] Laughs (D25, katakana): Maria フフフ "Fufufu" s038-1178, s038-1186, s080-1168; Misato's hiragana うふふ to the house "Hee hee" s038-0277/1150/1159/1317/1327, s050-0146/0336, s174-0175; Daigo はははッ "Hahaha!" s008-0275/0400, s144-0825; s072-0067 "Heh heh."
- [x] Capitals and continuations: s044-0501, s118-0159 (lowercase continuations); s076-0537, s118-1114, s166-0511, s206-0111, s210-0084 (capital after a full stop; s122-0033 and s106-0391 continue the line before and stay lowercase); stammers "X-Y" capitalised after the dash as house style (s148-0017/0034/0131/0156/0164/0176/0205, and 46 more lines game-wide: s000, s004, s040, s050, s076, s098, s116, s122, s144, s150, s152, s156)
- [x] Callbacks and echoes: s028-1380/1387/1388 match Daigo's dream (0275-0283); s050-1489 "Now... fall." (= 0027); s148-0038 = s146-0405; s166-1014 = 0967 "repent before"; s112-0396 "GUESTS" (= 0152); s178-0264 "this Tokyo"; s134-0023 "BOY", s148-0175 "HIGA-KUN" (emphasis dots); s124-0161 "You're..." (caps not in JP); s162-0059 "Hea...rt?"
- [x] Wording (reviewer's suggestion, faithful to the JP): s002-0865/1250 "{pm}, my man"; s002-0988 prophecy as a sentence; s008-0218 "They've"; s012-0129 "pretty boy"; s012-0952 "--the extra baggage--"; s012-1523; s012-1600; s016-0818; s016-0915; s022-0571; s022-0712; s022-1031; s022-1205/1206; s022-1305; s024-0066/0067/0072/0131/0170/0213; s026-0164; s026-0273/0274 (numbers spelled); s028-0420; s028-0874/1051/1235 "juvie"; s028-1264; s028-1620; s036-0026/0031/0033/0042 "Papa/Mama"; s036-0086; s038-0868; s038-1607/1608; s038-1838/1942; s042-0052; s044-0118; s044-0519; s044-1284; s046-0042; s046-0088; s050-0679/0680 (two sentences); s060-0880; s060-0984; s076-0126; s076-1186/1230; s078-0069; s080-1507; s082-0185; s086-1454; s102-0042; s104-0037; s106-0783; s106-1136; s106-1304 (dash dropped); s110-0166; s110-0663; s112-0054; s114-0171; s120-0270; s120-0657; s138-0668/0670; s144-1022; s144-1330; s144-1345; s148-0087; s158-0270, s160-0228/0614 (no comma); s160-0088; s160-0109; s162-0182; s166-0122; s168-0088; s170-0092 "--Here you are."; s170-0145/0146; s170-0429; s170-0711; s172-0097; s178-0122; s178-0172 "Who am I--you ask?"; s178-0189 "the likes of you"; s178-0306; s178-0321 "Magami -- 1F Hallway"
- [x] s144-1064 "...{pm}-kuuun~" (leading "..." added; the trailing one dropped: the whole call is one word and was wider than a row); s180-0162 "The future of {pr29} / and others--of humanity--" (たち kept; "and the others" did not fit the hand-set row)
- [x] Ruled D33 (JP ―。 = "--."): s026-0970/1019, s074-1473, s074-1540, s076-1028/1034/1056/1068/1101/1113/1146
- [x] Ruled D25 (katakana フフフ = "Fufufu" for anyone): s042-0027, s074-1060/1082/1139/1161 (Mizuki), s154-0727 (Kyouko)
- [x] Ruled D18 (caption over 168 px): s032-0001 "Sakurazuka High -- After School" (192 px; tight 180 px), s166-0041 "Kita Ward--Kisaragi Residence" (180 px)
- [x] Waived: hiragana ふふふ/うふふ is not under D25; the house rendering is "Hee hee" (≈700 lines): s010-0069, s174-0062/0079 (Anko), s174-0158, s174-0621 (Hongou), s176-0010/0016/0212 (Sayaka), s206-0009, s206-0043, s210-0004 (and s012-1014), s210-0017
- [x] Waived: s090-0074 霧島《アイツ》 "That guy" follows the glossary ruling that a ruby reading overrides the term (岩角《こいつ》 = "this guy"); s016-0459 keeps both {pr02} (name tokens must match the JP)
- [x] waived (user 2026-12-13: keep "they say"): s004-0100 魔人学園―――とな "Majin Academy, they say.": reviewer wants a bare "Majin Academy." for the title drop, but とな is in the JP; user's call
- [x] fixed (user 2026-12-13): s062-0327/0328 "my MASTER" / Your "MASTER"? -- あ《・》の《・》お《・》方: reviewer wants "my MASTER" (emphasis dots as caps, s058-0072) over today's "the one I serve" (line 11 above); user's call
- [x] waived (user 2026-12-13: D25 is Maria only): D25 scope: its text names Maria, but if katakana フフフ = "Fufufu" holds for anyone, 48 lines still differ (Mizuki 16 "Heh heh heh", Amano 9 "Hee hee hee", Fujisaki 7, Akebi 7, Anko 2, Rikudou 2, Mikado 2, others 3); user's call before converting
- [x] fixed (user 2026-12-13: house "Hee hee", one per character): Hiragana laugh per character: Hinano's ふふふ is "Hee hee" 14x / "Fufu" 10x (s050-0477/0550/0669/0694/0746, s080-0738 vs 0804), Amano's "Hee hee" 55x / "Fufu" 4x (s118-0878, s118-0944); pick one per character (user's taste; house default "Hee hee")

## Story pass Minors
Generated by tools/storyminors.py from work/qa/story/reports; tick here, the tick survives a rerun.

### s002-1
- [x] **s002-0060** - へへへッ、血液型と生年月日を教えて下さ～い. It changed from "Heh heh!" to "Heh heh heh!". Under D41, any laugh without its own Laughs-table row gets one "heh" per へ. This speaker is an unnamed 女生徒 with no row, so three へ make "Heh heh heh". It is a PS1 line (no `>>*`), so it is not a seam with new NDS text. -- waived: not a finding (follows D41)
- [x] **Continuity:** it follows "Me next--!!" (0059) and leads into "Kyaa! We're a perfect match!" (0061). -- waived: not a finding (positive note)
- [x] **Voice:** the bubbly classmate tone holds. "Heh heh heh" could read a little sly for a giggling schoolgirl, but D41 decides it, so I'm not flagging it. -- waived: not a finding (D41)

### s004-s010
- [x] s006-0191 - お前な―――、それじゃ、助け舟ぐらいだせよッ - "Then, man--" reads a little stiff where the pause falls - "Man-- then at least throw me a lifeline!" -- waived: taste
- [x] s008-0574 (`>>*`, narration) - から１年間、がんばりましょう。 - a fragment that repeats Maria's s008-0572 under a narration tag. If it ever shows on screen it looks like a stray echo. Check whether it is reachable. If it is, consider whether it should carry Maria's tag rather than the narration tag (EN "...let's do our best this year." matches the cut-off Japanese, so it isn't a translation error). -- waived: stray fragment, garbled-lines item (polish line 18); tags follow the JP
- [x] s006-0029 / s008-0027 / s008-0206 (untouched) - "But--when", "Up--we go", "I said--let's" use a dash with no space after it. The D40 lines use "-- " with a space - make these match the house dash style if a sweep covers mid-word dashes. -- waived: no written spacing ruling for "--" (D40 covers ―、/―。 only); style

### s012-2
- [x] **s012-1552 / 1554 / 1647 / 1649** (ハァハァッ): "Haah, haah." uses a comma and a full stop, while the changed s012-1522 and 1524 now use "Haah-- haah--". The Japanese differs (no ―― here), so they can stay different. This is only a note in case the polish pass wants one style for the swordsman's panting. Suggested EN: leave it, or "Haah, haah!" for the trailing ッ. -- waived: note only (JP differs; reviewer: can stay)

### s018-s020
- [x] **s018-0330 / s018-0481** (金髪の男 / 雨紋 へへへッ → "Heh heh heh"): matches D40 (Umon's laugh gets one "heh" per へ). The 金髪の男 speaker tag is Umon before he gives his name, so 0330 and 0481 now read the same, which is correct. It also matches Kyouichi's へへへ in this chapter (s018-0060, 0064, 0569). -- waived: not a finding (positive note)
- [x] **s018-0713** (あァ―――。 / ここは、共同戦線といこうか → "Yeah-- Let's call this a united front."): matches D40 (no period after a mid-line "--"). The beat is the same and it still follows on from Misato's "Then..." at s018-0712. -- waived: not a finding (positive note)

### s022-1
- [x] **s022-0112, s022-0236** - Komaki's へへへッ (3 へ) - she gets "Heh heh" here, while Kyouichi's same へへへッ (0257, 1246) is "Heh heh heh". The laugh table covers へへへ only for Kyouko ("Hehehe"), and its count rule gives 3. Suggested EN: "Heh heh heh, we were just saying how tough the Student Council has it." / "Heh heh heh." The alternative is a table ruling for Komaki's へへへ (the controller's call). -- waived: Komaki's へへへ is "Heh heh" in ~30 lines (one spelling per character); a Komaki へへへ row in the shared Laughs table is an owner/cross-repo call

### s022-2
- [x] s022-1566 - narration いつもの日常… ("the usual everyday") - the same Japanese words appear in Sagaya's speech at s022-1497 as "The same old days...", but this NDS line says "Just another ordinary day...". The new line reads well into s022-1567 ("But that day was different."), and a player of either branch sees only one of the two lines. Only a consistency nit - suggested EN: keep "Just another ordinary day...", or match 1497 with "The same old days...". -- waived: ruled in line review (polish line 8: "Just another ordinary day...")
- [x] **Seam at 1565→1566→1567:** the narration hands straight back to Sagaya's flashback, same voice and wording as 1498–1505. -- waived: not a finding (positive note)
- [x] **Kyouichi (1480–81):** angry and slangy; the jealousy over the name "Aoi" comes through. -- waived: not a finding (positive note)
- [x] **Sagaya:** his creepy, childish-possessive voice holds all chapter (くくく = "Heh heh heh", the stammers, the "reborn" motif). -- waived: not a finding (positive note)
- [x] **Fujisaki:** goes from rough (ぬるま湯…嬢ちゃん, the bullying speech) to coaxing and soft with Reiji (1556–60). The Japanese changes the same way. Her laugh フフフッ = "Hee hee" follows the glossary. -- waived: not a finding (positive note)
- [x] **Kouji callback (1522/1591):** left as a cut-off with no reveal, as in the Japanese. -- waived: not a finding (positive note)
- [x] **Komaki:** keeps her blunt sympathy, and her {pr03} tag lines match each other across the branches. -- waived: not a finding (positive note)
- [x] **Repeats and jumps** (1499–1555 against 1568–1624; 1530/1542 and 1547) are choice branches, not continuity breaks. -- waived: not a finding (positive note)

### s024-s026
- [x] **s026-0063** "Daigo------": keeps the 6-dash run (D33) and drops the period (D39). Still reads as the trailing-off end of the mysterious voice's taunt, and the caption after it starts a new scene. -- waived: not a finding (positive note)
- [x] **s026-0892** "Geez!": fits D39 (Komaki もう = Geez). Her exasperation at Kyouichi is intact. -- waived: not a finding (positive note)
- [x] **s026-0970 / s026-1019** "...or just a plain fool--": drop the period per D39. Shigure's trailing-off musing still runs into "You're an interesting one...". These are the same line in two branch replies, so the repeat is not a continuity issue. -- waived: not a finding (positive note)

### s028-1
- [x] s028-0250 - そうだ―――。参考になるかわからんが (Shigure has just remembered something) - Coming right after Daigo's "Yeah, we're counting on you," "That's right--" reads as Shigure agreeing with Daigo, not remembering. The wording was there before this change. - `Oh, right-- I don't know if it'll help, but` -- fixed: "Oh, right-- I don't know if it'll help, but" (そうだ = recalling, meaning error)
- [x] s028-0411 / s028-0420 (`>>*`) - Kyouko's fake-nurse act: いらっしゃいませーッ / わたしィ～、見習い看護師でェ～ - In the same scene, 0415, 0419 and 0440 stretch letters ("emergencyyy", "Whaaat", "Well theeen"), but these two use `~`. The style reference keeps `~` for Urami and Takamizawa. - `Welcome to our stooore!` / `I'mmm a trainee nuuurse,` -- fixed: "Welcome to our stooore!" / "I'mmm a trainee nuuurse," (style-reference: `~` only for Urami, Takamizawa)

### s028-2
- [x] s028-1604: 怪我の功名 plays on Misato's "don't get hurt" (怪我), and "lucky blunder" loses that pun. It's fine as it stands; an optional alternative is "Well, guess that's what you'd call a happy accident." -- waived: optional (reviewer: fine as it stands)

### s038-2
- [x] **Anko and Komaki laughs, s038-1613, s038-1686, s038-1830 and s038-1934** (Komaki's line appears twice in the script, the other copy is 1830). The Japanese is へへへ / へへへッ, but the English is "Heh heh". D39 covers only Kyouichi, so this is not a violation. The Laughs table counts one "heh" per へ, though, so these lines could be checked for consistency: "Heh heh heh..." (1613), "Heh heh heh." (1686, 1830, 1934). Only change them if the D39 sweep is meant to cover them. -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh", one spelling per character)

### s040-s042
- [x] **s040-0220**: The Japanese speaker tag is 如月 (Kisaragi), but the line is Amano's explanation. It ends in her feminine なの and continues straight on from 0219. Kisaragi isn't in the scene yet; he first appears at 0376. So the player sees "Kisaragi" on Amano's line. The JP tag is wrong in the original too (the line was copied from 0427). Fix: retag it Amano if the build allows a speaker override. If not, log it as a native slip. -- waived: speaker tag comes from the JP data (tags follow the Japanese)
- [x] **s042-0128**: Komaki's ヘヘヘッ is "Heh heh." That reads as a smirk, not her sheepish giggle, and the Laughs table spells ヘヘヘ as "Hehehe". Fix: "Hehehe." -- waived: Komaki's katakana ヘヘヘ is "Heh heh" in all 3 lines (one spelling per character)
- [x] **s040-0563**: 飛水流 is "The Hisui school". The glossary entry is "the Hisui clan" (Hisui-ryuu where a school name is needed). "School" reads fine here; it's only a glossary mismatch. Fix: "The Hisui-ryuu excels above all at water arts." or keep it and add "school" to the glossary. -- waived: "Hisui school" as s164-0023 (story pass, polish line 37)
- [x] **s040-0677** (`>>*` line): ドイン（京一・怒・夏）, a stray dev label shown as "Doin (Kyouichi, Anger, Summer)". Already waived in `docs/polish.md:228`, so not raised again. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **s040-0640** (the other `>>*` line): It reads on cleanly from 0639 and into Suikaku's "Accursed descendant of the Hisui..." Kisaragi stays calm and curt, matching his voice. -- waived: not a finding (positive note)
- [x] **Voices**: All characters stay consistent with the style reference through the chapter, including Mizuki's archaic sermon and the Baudelaire poem. -- waived: not a finding (positive note)
- [x] **Callbacks hold**: -- waived: not a finding (positive note)
- [x] **Emotional beats**: Mizuki's death scene and Misato's "watching people die" outburst are as strong as the Japanese. -- waived: not a finding (positive note)
- [x] **Laughs**: Laugh spellings follow the glossary's Laughs table (Mizuki "Heh heh heh", Amano "Hee hee", Daigo "Hahaha"). -- waived: not a finding (positive note)

### s044
- [x] s044-0678 - ヘヘヘッ、夏休みだってのに… - "Heh heh" has two laughs for three へ. The Laughs row that covers anyone without a row of their own (D39-D41) wants one "heh" per kana. - "Heh heh heh, sorry for calling you out during summer vacation." -- waived: speaker is Komaki; D41 keeps Komaki へへへ/ヘヘヘ = "Heh heh" (one spelling per character)
- [x] s044-0682 - へへへッ、サンキュッ - same thing: three へ came out as "Heh heh". - "Heh heh heh, thanks!" -- waived: Komaki, D41 existing spelling "Heh heh"

### s050
- [x] **s050-0123** (Kyouichi へへへッ → "Heh heh heh."): this is his leering beat about the "shrine keeper's daughter". It matches the count he uses later in the chapter (0986 "Heh heh heh.", 0994 "Heh heh heh--") and still sets up 0124's "classic Japanese beauty" line. -- waived: not a finding (positive note)
- [x] **s050-0399** (Yukino へへへッ → "Heh heh heh, sorry, sorry."): this is her entrance after the earlier "Hahaha, sorry, sorry" (0268). It reads as the same brash girl, and the count follows D41's kana-count default. -- waived: not a finding (positive note)
- [x] **s050-1479 / s050-1515** (Sakuma へへへッ… → "Heh heh heh..."): these are branch repeats of his cowering appeasement laugh after Daigo transforms. The ellipsis and the lines around them ("I was just messing around a little, right?", "Eep!!") keep the nervous tone. The laugh now has the same spelling as his gloating へッへッへッ (1397, 1430, 1436, 1443, 1453). That is fine, because the Japanese is the same laugh, and the context makes the shift from bravado to fear clear. The beat isn't lost. -- waived: not a finding (positive note)

### s056-s064
- [x] s060-0530 "All right--": the comma removal follows D40. The line still runs straight into s060-0531, "now that we know where it is, all that's left is to storm in!!" The lowercase continuation fits the JP ―、 split, and Anko's voice is unchanged. The Daigo lines just before it are alternative replies, so the seam is fine. -- waived: not a finding (positive note)
- [x] s060-0618 "All right--": the comma removal follows D40. The JP よしッ―――、 is cut off by the woman's voice in s060-0619, and the bare dash reads as that interruption. Daigo's voice is unchanged. -- waived: not a finding (positive note)

### s070-s072
- [x] **s072-0088–0091** (Amano narration). JP: 家宅捜索した結果、…それぞれ発見された. Problem: an unchanged line; the sentence starts with police doing the searching and ends in the passive "were found", so the bones and body hang off a clunky "and". Suggested EN: "...police searched the family's / Yagyuu Shinkage-ryuu dojo in Todoroki, Setagaya Ward, / and found many skeletonized human remains in the garden and the family head's body, dead under unnatural circumstances, in the dojo. / (0091 left empty or folded in)". If 0091 must keep its own text: "...in the dojo, / each turned up in the search." -- waived: grammatical compound sentence in the JP box order; taste

### s074-2
- [x] s074-1583: JP `美里 ]月日が流れるのが、あっというまだったわ…` is the same text as s074-1580, but the English differs. s074-1580 reads "The months just flew by...", while this NDS-only (`>>*`) line reads "The time went by in the blink of an eye...". Suggested EN: `Misato ]The months just flew by...` -- waived: stray fragment (`美里 ]`), garbled-lines item (polish line 18)

### s080-1
- [x] s080-0351 - 小蒔 へへへ～ッ、よかったね、葵！！ - "Heh heh!" gives two laughs for three へ. Komaki's row in the Laughs table only covers えへへ, so the rule for へへへ is one "heh" per へ (D39-D41). - "Heh heh heh! Good for you, Aoi!!" -- waived: D41 keeps Komaki へへへ = "Heh heh" (existing spelling; no glossary row yet, owner call)

### s080-2
- [x] s080-1510 (the only `>>*` line) - JP is a stray narration piece, `　　　　戻ってきたみたいだしねッ。` ("…looks like they've come back!"). It is a leftover copy of the end of s080-1433, and the block after it (1511+) repeats the staff-room scene, so the player probably never sees it. - The English adds "besides," which is not in this piece: それに is in s080-1432, already translated as "And------". It also starts with a lowercase letter, and its wording doesn't match the line it copies ("looks like the other two are back too!"). If it ever showed, it would read as a broken sentence. - Suggested EN: `looks like they've come back!` (or the s080-1433 wording, if the extra words fit). -- waived: ruled in line review (polish line 13); stray tail, none shows in game (polish line 18)
- [x] Kyouko 1413–1426 carries on from s080-1 (the "Miss Kyouko Tohno" sentence is split across two lines and still reads on). Her voice stays sassy. -- waived: not a finding (positive note)
- [x] Inugami's branch replies stay dry and gruff: "Hmph", "you lot", "greenhorns". -- waived: not a finding (positive note)
- [x] Maria: "Fufufu" in every line, follows D25. The センセイ line becomes "I". -- waived: not a finding (positive note)
- [x] Misato: "Hee hee" for うふふ, follows the laugh table. -- waived: not a finding (positive note)
- [x] Kyouichi and Daigo stay in their usual voices. -- waived: not a finding (positive note)
- [x] No continuity breaks between branches and no late reveals given away. -- waived: not a finding (positive note)

### s082-s084
- [x] **s082-0197** (Akai): `へへへッ` -> "Heh heh heh". Correct under the Laughs table: Akai has no row of his own, so the "anyone without a row" rule (D39-D41) applies, one "heh" per kana. The line still flows from Akai's "Hold it right therrre!!" (0195) into the friendship-token gift (0198) and Daigo's "he really seems to have taken a liking to you" (0201). His hammy, friendly voice is unchanged. -- waived: not a finding (positive note)

### s086-1
- [x] Kyouichi へへッ = "Heh heh" (0409, 0410, 0429) -- waived: not a finding (follows the Laughs table)
- [x] Thug ククク = "Heh heh heh" (0392) -- waived: not a finding (follows the Laughs table)
- [x] Komaki えへへ = "Ehehe" (0313, 0904, 1109) -- waived: not a finding (follows the Laughs table)
- [x] Kyouko ふッふッふッ = "Heh heh heh" (1087) -- waived: not a finding (follows D41)

### s086-2
- [x] s086-1462 / s086-1463 - 我の邪魔を… / 我の邪魔をするものはあァァ… (the spirit repeats itself and draws the second one out) - the JP repeats the same phrase, but the EN uses two different verbs ("hinder" / "stand in my way"), so the echo is lost. - `Those who get in my way...` / `Those who get in my waaay...` -- waived: taste
- [x] s086-1532 / s086-1613 and s086-1534 / s086-1615 - あの方の創る獣の王国 / あの方の王国 (あの方 is a reverent "that one") - "that person" sounds flat and clinical for a possessed man in awe of his master. Without giving the master's identity away: - `The kingdom of beasts that one will create------` / `that one's kingdom--` -- waived: あの方 is plain (no emphasis dots); the s062 "MASTER" ruling covers あ・の・お・方 only
- [x] s086-1540 / s086-1621 - それより今は、彼女を探すのが先――― - "More importantly, right now finding her comes first--" is clunky. - `Anyway, finding her comes first right now--` -- waived: taste
- [x] s086-1520 / s086-1563 - きゃあッ / きゃッ (少女の声 / 少女, both Sayaka) - the same voice gets "Eeek!!" in one place and "Kyah!!" in another; the file uses "Kyah!!" elsewhere (s086-1451). - `Kyaah!!` at s086-1520 -- waived: different kana (きゃあ vs きゃ); 1563 fixed to "Kyah!!" last round
- [x] The repeated blocks (s086-1603–1680 repeat s086-1522–1599) and the jumps at s086-1449→1450 and s086-1489–1492 are other branches or replies. -- waived: not a finding (positive note)
- [x] "Ves... sel...?" at s086-1465 says what ウツワ says and adds nothing. -- waived: not a finding (positive note)
- [x] Voices hold all through: -- waived: not a finding (positive note)
- [x] Split sentences stay split in order: s086-1524/1525, 1553/1554, 1533/1534. -- waived: not a finding (positive note)

### s094-s096
- [x] **s094-0009** (Komaki, もうッ): "Geez" now follows the D39 ruling for Komaki's もう, and it matches her other もう line, s094-0597 "Geez!!". The line is still angry and exasperated. -- waived: not a finding (positive note)
- [x] **s094-0086** (Amano names Hodoro): the trailing "------" with no period still reads as a held beat. The next line, s094-0087 "That's who the possessor really is.", follows on cleanly. -- waived: not a finding (positive note)
- [x] **s094-0270** (Misato, 神聖な輝き): "It's such a holy radiance------" now holds the beat into the Huojin release at s094-0271, with no period cutting the flow. -- waived: not a finding (positive note)
- [x] Kyouichi へへッ is "Heh heh". -- waived: not a finding (positive note)
- [x] Hodoro ひひひひひ is "Hee hee hee hee hee" and ククククク is "Heh heh heh heh heh". -- waived: not a finding (positive note)
- [x] Ryuu ははッ is "Ha ha", spaced. -- waived: not a finding (positive note)

### s098-1
- [x] **s098-0474** (京一 お前なァ、 → "Geez, you..."): elsewhere in the chapter Kyouichi's exasperation is "Jeez" (0095, 0298, 0377, 0476). Since D39, "Geez" is Komaki's もう word, so this line blurs the two voices. Suggested EN: "Man, you..." -- waived: taste (no ruling reserves "Geez" for Komaki)

### s104
- [x] s104-0018 (五光ッ―――。 / 俺は、コイコイしないぜ。): dropping the period after the mid-line dash follows D40. The man still calls Five Brights and refuses koi-koi to end the round, which sets up Kyouichi's "F-Five... Five Brights!?" in s104-0019, so the card game stays coherent. -- waived: not a finding (positive note)
- [x] s104-0133 (えへへへへ…): え plus four へ gives "Ehehehehe", which is one "he" per へ as D41 asks. Anko's gleeful entrance still reads the same and leads into Daigo's "unusually good mood" in s104-0135. -- waived: not a finding (positive note)

### s106-1
- [x] Dropping the comma after "--" matches the D40 dash cleanup. -- waived: not a finding (positive note)
- [x] The name tokens match the Japanese, in given-name-first order. -- waived: not a finding (positive note)
- [x] It still follows on from 1054 ("So you came, whelp of the Mikado."), so the old man greets Mikado and then the hero. -- waived: not a finding (positive note)
- [x] The pause keeps the menace, and Daigo's "Who's there--!!" (1056) still answers it naturally. -- waived: not a finding (positive note)

### s108-s110
- [x] s110-0931 - はははッ、お前、本当はわかってねェな？ - laugh count: the table's Kyouichi row says ははは = "Hahaha", but the line has "Haha!" - "Hahaha! You don't really get it, do you?" -- fixed: "Hahaha! You don't really get it, do you?" (Laughs table)
- [x] s110-0938 - はははッ。お前も結構いうねェ。 - same laugh count problem - "Hahaha! You've got a mouth on you too." -- fixed: "Hahaha! You've got a mouth on you too." (Laughs table)

### s112-s114
- [x] **NDS-only line s112-0203** ("But in the end, over all those long ages,"): reads on cleanly from 0202 into 0204–0205, in Doushin's voice. "they" clearly means the formations. -- waived: not a finding (positive note)
- [x] **Voices hold all chapter:** -- waived: not a finding (positive note)
- [x] **Ryuu's two old men are kept apart:** "Gramps" is Doushin and "Grandpa" is Ryuu's own grandfather. s114-0028 has "Gramps Doushin" and s114-0050 has "Grandpa". -- waived: not a finding (positive note)
- [x] **Jokes land:** -- waived: not a finding (positive note)
- [x] **Reveals and callbacks come where the script puts them:** Vessel of Kouryuu, Genma's son, Vessel of Light/Shadow, Bearer of the Evil Star (s112-0347, then s114-0154/0218), Munetaka Yagyuu. -- waived: not a finding (positive note)
- [x] **Emphasis is consistent:** the dotted words come out as caps every time (MAGAMI, GUESTS, WAS). -- waived: not a finding (positive note)
- [x] **Branch repeats are expected:** the Ryuu and Doushin versions of the s114 Kidou explanation, s112-0450/0455, and s112-0013–0016. -- waived: not a finding (positive note)
- [x] **Terms match the glossary:** Demon Gate, kotodama, Kouryuu's Lair, <Dragon's Lair>, Five-Color Fudou, Kidou. -- waived: not a finding (positive note)

### s116
- [x] s116-0904 - マリィ ヘヘッ、フシギだねッ - "Hehe" doesn't follow the table. Marie's row only covers えへへ/エヘヘ, so ヘヘ falls under "anyone without a row", which gives "Heh heh". But "Heh heh" reads too smug for Marie. Suggested: keep "Hehe" and add a Marie carve-out to the table, or change it to "Ehehe, it's a mystery!" to match her other laughs. -- fixed: "I wonder why... Heh heh, it's a mystery!" (D41 default; her only ヘヘ line; a Marie carve-out is an owner call)
- [x] s116-0019 / s116-0093 - captions 桜ヶ丘中央病院―――病室 / ―――ロビ― - The two captions use different formats: "Sakuragaoka -- Sickroom" and "Sakuragaoka Hospital Lobby". Suggested: "Sakuragaoka Hospital -- Sickroom" / "Sakuragaoka Hospital -- Lobby". -- waived: D18 short captions (168 px box); glossary 桜ヶ丘中央病院 row keeps the short forms
- [x] s116-1117 - caption 新宿区―――新宿一丁目 - "Shinjuku Ward -- 1-chome" spaces the dash, but the other Shinjuku Ward captions in this file don't ("Shinjuku Ward--Shinjuku-dori"). Suggested: pick one form; "Shinjuku Ward--Shinjuku 1-chome" fits the rest. -- waived: caption dash spacing has no ruling (both forms used, tight "--" where width needs it, D18)

### s118-1
- [x] s118-1214 | 京一 | へへッ、一応、いっておくぜ。 → "heh heh, I'll say it anyway." This matches the glossary Laughs row for へへ (Kyouichi has no row of his own, so each kana is one "heh", spaced: "Heh heh"). It is lowercase because it continues mid-sentence from s118-1213 ("...I've got nothing to give you, but"), which is right. It also reads the same as the other branch's Kyouichi laughs: s118-1200 へへへッ "Heh heh heh", s118-1237 へへッ "Heh heh", s118-1417 ヘヘヘ "Heh heh heh". The voice and the Christmas beat with Kyouichi are unchanged. -- waived: not a finding (positive note)

### s118-2
- [x] s118-1656, s118-1657 (`>>*`, narration) - JP is leftover tails of other lines: 「ぞ、{pr02}！！」 is the end of 1655 and 「挨拶にいかんとなァ」 is the end of 1576 - the EN copies the tails ("go, {pr02}!!" / "have to go pay my respects."). They sit between Daigo's "Let's go" and a repeated block, so they're probably never shown. If they can be shown, a narration box with half a sentence reads as broken. Suggested: check whether they can show; if they can, use the full lines ("Let's go, {pr02}!!" / "I ought to bring them some fine sake when I pay my respects.") or keep them as they are if they're dead data. -- waived: stray fragments, same class as the garbled-lines item (polish line 18)
- [x] s118-1565 - 美里もいうようになったな (Kyouichi speaking to Misato) - the third person "Misato's learned…" feels slightly off when he says it to her face. Suggested: "Heh heh, you've learned to talk back, Misato." -- waived: faithful (the JP is third person too)
- [x] s118-1637 / s118-1718 - Rikudou's フフフ is rendered "Hee hee" per the "others" row of the Laughs table. It's correct under the ruling but soft in the middle of a menacing speech. No change unless the controller wants a Rikudou row (e.g. "Heh heh heh", the same as her ククク). -- waived: D36 (characters other than Maria keep their own laugh)

### s122-2
- [x] **s122-1413**: JP gist is ワタシは、アナタを…… (cut off, "you" as the object). The English names a feeling outright, which makes the confession a little more explicit than the JP. That is acceptable. Optional alternative if you want it closer to the JP: "I... you......". -- waived: optional (reviewer: acceptable)

### s124-s136
- [x] **s126-0033** - 桜ヶ丘中央病院ロビ― (Sakuragaoka Central Hospital lobby) - the caption drops "Central", but s126-0010 calls the same hospital "Sakuragaoka Central Hospital" - "Sakuragaoka Central Hospital Lobby", if it fits. -- waived: glossary (桜ヶ丘中央病院: "Sakuragaoka Hospital Lobby" keeps the short form; D18)

### s138-s142
- [x] **s138-0410, s142-0009, s142-0043, s142-0055, s142-0058, s142-0126**: JP ――― is rendered as "--" with no space after it ("Never mind that--this way", "You--got any plans", "I see--if that's what you say--", "{pr00}--you sure", "Well--figures", "Whoa--the ceremony's"). The chapter's usual style puts a space after, as in "Tohno, you--" and "Spring-- the season". Suggested EN: "Never mind that-- this way.", "You-- got any plans after the ceremony?" and so on. -- waived: no written spacing ruling for "--" (D40 covers ―、/―。 only); style
- [x] **s138-0768**: (caption) 墨田区―――白髭公園 is shown as "Sumida Ward--Shirahige Park", while every other caption uses " -- " (e.g. "Magami Academy -- Rooftop"). Suggested EN: "Sumida Ward -- Shirahige Park". -- waived: caption dash spacing has no ruling (55 tight / 30 spaced Ward captions; tight where width needs it, D18)
- [x] **s142-0129**: 壬生 shows as "(untranslated)" at the end of the file. It is probably a truncated trailing fragment, but check it at build time. -- waived: listed in the garbled-lines item (polish line 18)

### s170-s172
- [x] s170-0698 (untouched line) - Assassin A ヘヘヘッ, followed straight away by Assassin B クックックッ - Both lines now read "Heh heh heh.", so two different laughs in the Japanese come out the same, back to back. The speaker tags are the only thing telling them apart. The Laughs table has no "anyone" row for ヘヘヘ; Kyouko's row uses "Hehehe". - Suggested EN: `Hehehe.` -- waived: both follow the table count (ククク = "Heh heh heh"; no ヘヘヘ row for anyone but Kyouko); taste

### s174-s178
- [x] It is accurate, and it keeps 生きられる, which the old "can be strong" dropped. -- waived: not a finding (positive note)
- [x] It answers s178-0369 ("It's true, people are weak") and leads into Maria's reply at s178-0371 ("Are you saying that's love?"). -- waived: not a finding (positive note)
- [x] Inugami still sounds terse and dry. -- waived: not a finding (positive note)
- [x] It also echoes Iwayama's 強くは生きられない at s178-0280 ("I can't live as strongly as you"). That echo is in the Japanese too, so this is a gain, not a problem. -- waived: not a finding (positive note)

### s180-s210
- [x] s210-0039 - 比良坂 へへへ…。笑わないでね (a shy giggle before she tells her dream) - "Heh heh heh..." follows the D41 kana-count rule, since Hirasaka's row only covers えへへ. Next to "Please don't laugh" it still reads as embarrassed. On its own, though, "Heh heh heh" sounds like a sly chuckle (Kurusu and Magatsu use it in this same file), which is harder than her soft, wistful row. If the controller wants it softer, add a row for gentle girls' へへへ written joined, as Kyouko's ヘヘヘ is: "Hehehe... Please don't laugh." This is a choice to make, not a defect. -- waived: follows D41 (set in the D41 sweep); softer row is an owner call
- [x] s210-0005 - 小蒔 へへへッ - "Heh heh" (2) is used for 3 kana, while s210-0039 a few lines later now uses 3 for the same kana. D41 says Komaki/Kyouko へへへ = "Heh heh" is an existing row that stays. glossary.md has no such Komaki row, and its Kyouko row gives ヘヘヘ = "Hehehe", which contradicts D41's note. Add the Komaki へへへ row to the Laughs table, or reword the D41 note, so later reviewers stop flagging it. -- waived: D41 keeps Komaki へへへ = "Heh heh"; adding the row to the shared Laughs table is an owner/cross-repo call
