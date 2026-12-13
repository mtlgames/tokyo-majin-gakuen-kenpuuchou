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
- [x] s002-1467 (the only `>>*` line) - (narration) けだな。, the stray tail of あとは、３階だけだな - the English "...the 3rd floor." has no speaker and sits between two "Let's go, {pr00}." lines. If a player can ever reach it, it reads as a stutter, though the Japanese is just as broken, so it is probably dead text. Worth checking whether it can be reached. If it shows, it could repeat the full line under Kyouichi: "That just leaves the 3rd floor." -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s002-0003 - 男生徒Ａ くくくッ - three く should be "Heh heh heh" by the laugh table, not "Heh heh." Suggested: "Heh heh heh. We'll teach you who you're messing with..." -- fixed
- [x] s002-0006 - 男生徒Ｃ けけけけッ - the laugh table gives thugs ケケ/ケケケ = "Keke/Kekeke", but this has "Keh heh heh heh!" Suggested: "Kekekeke!" -- fixed
- [x] s002-0412 / 1090 / 1436 / 1506 - 杏子 ふふふふッ - the table says four or more ふ = "Hee hee hee", but these have "Hee hee hee hee." Suggested: "Hee hee hee." -- fixed (also s154-0408/1086/1432)
- [x] s002-0128 - 小蒔 キミも節操ないなァ (the hero hits on Komaki right after Aoi) - "You sure don't hold back, huh?" is a bit soft for "you'll go for anyone." Suggested: "Wow, you'll go for anyone, huh?" -- fixed (also s154-0124)
- [x] **Names and continuity:** the name tokens and their order stay consistent. Kyouichi's sudden polite act works ("Tohno-san, sensible head of the sensible Newspaper Club", "Good day!"), and so do the callbacks: Madonna, "First-class at running away", the graduation trouble with Inugami, Anko's "Phantom Thief Lupin", the hospital threat. -- waived: not a finding (positive note)
- [x] **No early reveals:** Maria's argument with Inugami (s002-1125, "they don't care who they hurt") keeps her hatred of humans vague. Inugami repeating the hero's name stays only a hint, and Urami's fortune gives nothing away. -- waived: not a finding (positive note)
- [x] **Voices:** Kyouichi, Komaki, Misato, Maria ("Fufufu"), Kyouko, Urami (with "~"), Sakuma and Inugami all stay in character from start to end. -- waived: not a finding (positive note)

### s004-s010
- [x] **s004-0100** – 魔人学園―――とな (the title drop) – "Majin Academy, they say." "They say" weakens the title drop and repeats "came to be called" from 0099. – Suggest: "Majin Academy." -- waived: user ruling D36 (keep "they say")
- [x] **s006-0001** – caption 数日前 = "a few days ago" – "Days Ago -- Old School" reads clipped. – Suggest: "A Few Days Ago -- Old School" -- fixed
- [x] **s008-0274 / s008-0375 / s008-0463** – same laugh へへへッ – Komaki's is "Hehe." in 0274 but "Heh heh" in 0375. Kyouko's is "Hehe." in 0463, but the laugh table gives Kyouko "Hehehe". – Suggest: one form for all three, e.g. "Hehehe" ("Heh heh" can stay for 0375, which is a whispered aside). -- fixed (both "Heh heh", the house へへへ; the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] Sakuma's fight → Daigo's apology → Daigo's challenge → the defeat aftermath. -- waived: not a finding (positive note)
- [x] The vanished couple in the prologue → Maria's homeroom warning → Komaki's ghost rumour → the rescue in the Old School Building. -- waived: not a finding (positive note)
- [x] The red light (the bats) and the blue light stay distinct. -- waived: not a finding (positive note)
- [x] Misato coming back is explained (she sent Anko to get a teacher). -- waived: not a finding (positive note)

### s012-1
- [x] s012-0112 (>>*) - 子ども《ガキ》なんだから、京一は。 is said straight to Kyouichi - the EN talks about him in the third person ("Kyouichi's such a brat. He just follows..."), which reads like an aside to the others. The EN also loses the brat→instincts set-up that Kyouko echoes in 0222 ("acts wherever her instincts lead her"). - "You're such a brat, Kyouichi. You just follow your instincts!" -- fixed
- [x] Laugh table (D25/D36), PS1 lines: -- fixed (Urami recounted game-wide, Misato 1014 = s210-0004, Komaki 1057, Kyouichi 1386); Kyouko's hiragana へへへ keeps the house "Heh heh" (table "Hehehe" is her katakana ヘヘヘ)
- [x] s012-0952 - 女の子《よけいなモノ》を捜してないで - "quit scouting the crowd for girls, those 'extras' of yours" is clunky. - "In other words, quit hunting for distractions -- girls -- in the crowd," -- waived: D43 sync line (same as PS1/Oboro); reads fine
- [x] s012-0642, 0672, 1246 - the EN has hand-typed " / " breaks (0642 gives 4 rows), unlike every other line. The brief puts row breaks out of scope; flagged only so someone checks they aren't stray hard breaks against MAX_ROWS=2. -- waived: D17 pages (4 rows = 2 pages); validate ok
- [x] 0101 Daigo "What are you, a kid?": reads on from "you killjoy!!", Daigo's voice. -- waived: not a finding (positive note)
- [x] 0310 Kyouko: follows "invite Sensei too" correctly. -- waived: not a finding (positive note)
- [x] 0639 Inugami "You're good at playing dumb.": terse and dry; leads into "So I was seeing things...". -- waived: not a finding (positive note)
- [x] 0750 Maria: warm, -kun kept; follows "Fufufu" fine. -- waived: not a finding (positive note)
- [x] 0112: see Minor above. -- waived: not a finding (positive note)
- [x] Komaki's "Misa-chan" and Misato's "Anko-chan"/"Kyouko-chan" both follow the JP. -- waived: not a finding (positive note)
- [x] Inugami's cherry-blossom and death speech keeps its foreshadowing ("a human who doesn't know death") without saying more. -- waived: not a finding (positive note)
- [x] Daigo's two-winters-ago memory stays vague. -- waived: not a finding (positive note)
- [x] Repeated scenes (club room vs main gate, arrival orders) are alternative branches. -- waived: not a finding (positive note)

### s012-2
- [x] **The one NDS-written line, s012-1625** (narration "じゃあ、後で…。"): "See you later..." uses the same wording as Maria's s012-1623 and fits between Komaki's two "Bye, Sensei." lines. -- waived: not a finding (positive note)
- [x] **Laughs match the table:** Maria Fufufu/Ufufu; the swordsman's Heh heh heh heh heh (くくくくく) and Kekeke(ke). -- waived: not a finding (positive note)
- [x] **How people address each other matches the Japanese:** Aoi, Misato-chan, Sakurai-chan, Tohno, Maria-sensei/Sensei, {pm}-kun. -- waived: not a finding (positive note)
- [x] **Split sentences carry on:** 1440→1441 and 1445→1446. -- waived: not a finding (positive note)
- [x] **Repeated stretches:** the branch replies (1455–1465) and the replayed attack scene (1627–1666) are the script's repeats, not breaks. -- waived: not a finding (positive note)
- [x] **The bite stays a hint:** "(Chomp)" in 1558/1653 is just ガブッ, so nothing about Maria's true nature leaks early. -- waived: not a finding (positive note)
- [x] **Voices hold:** Kyouichi is slangy and teasing, Daigo firm, Komaki "C'mon!/Geez!", Kyouko jumps at the scoop, Maria warm but firm as the students' guardian. -- waived: not a finding (positive note)
- [x] **The cursed-blade riddle still works** (1474–1476). -- waived: not a finding (positive note)

### s014-s016
- [x] s014-0088 (`>>*`, narration) - JP `ｵゃ、ずらかるぜ。` is a garbled fragment of 0084's `よっしゃ、ずらかるぜ`, and 0089-0091 repeat 0085-0087 word for word - this is probably leftover script data nobody reaches. If a player can reach it, they get a narration box that just says "...let's scram." - check in game that it's dead; if it shows, match 0084: "All right, let's scram." -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s016-1153 (`>>*`, narration) - same kind of fragment (`ｽし、みんなで行くとするか` = 1152's `よし…`) - same point: if it's reachable, "...so let's all go." as narration reads like a stray box - copy Daigo's 1152/1150 line instead. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s016-0784 Kyouko - `ふふふッ` - the laugh table says three ふ (everyone else, Kyouko included) = "Hee hee" - "Hee hee." -- fixed
- [x] s016-0933 Kyouko - `へへへッ` - the table gives Kyouko's ヘヘヘ as "Hehehe", not "Heh heh" - "Hehehe." -- waived: hiragana へへへ = house "Heh heh" (19 of 21 Kyouko lines); the table's "Hehehe" is her katakana ヘヘヘ
- [x] s016-0459 Daigo - `{pr02}も{pr02}だぞ` ("you're just as bad") - the English uses the hero's name twice in one box, which is clunky with a long name - "{pr02}, you're just as bad. Honestly..." -- waived: name tokens must match the JP (both {pr02} kept, as polish line 49)
- [x] The 5 NDS-new lines are fine where they join the PS1 text: -- waived: not a finding (positive note)
- [x] Voices stay on model all chapter: -- waived: not a finding (positive note)
- [x] Other checks: -- waived: not a finding (positive note)

### s018-s020
- [x] s018-0350: in 0069 and 0495 Karasu says 僕や奴の他にも《力》を持った人間がいたとは. In 0069/0495 the English says "others besides **him and me**", but when Daigo quotes it back here he says "Besides **me and him**". The callback should match what Karasu said. Suggested EN: `"Others besides him and me have <Power>..."`. -- fixed
- [x] s018-0516 vs s018-0089: the Japanese line is the same in both routes (鴉の王たる《力》を授けてくれた…ね), but 0089 ends "...yes." and 0516 ends "...you see." Pick one ending for both. Suggested EN: `Who granted me the <Power> to be king of the crows... yes.` -- fixed
- [x] s018-0715: Komaki's へへへッ is "Hee hee". The laugh table gives "Hee hee" for ふふ, not へへ; her giggle elsewhere (えへへ) is "Ehehe". This is a PS1 line, so it's for the polish pass only. Suggested EN: `Ehehe, glad to have you!` -- fixed ("Heh heh", the house へへへ)
- [x] 0131/0558 lead straight into 0132/0559. -- waived: not a finding (positive note)
- [x] 0694 matches 0387 "Let's see...". -- waived: not a finding (positive note)
- [x] 0847 picks up the flashback's 《力もつ者》. -- waived: not a finding (positive note)
- [x] 0965/1014 continue 0964 and repeat "darling children" from 0950. -- waived: not a finding (positive note)
- [x] The 0989/0990 echo repeats 0988. -- waived: not a finding (positive note)
- [x] Kyouichi stays brash, with "yours truly" and "blondie". -- waived: not a finding (positive note)
- [x] Umon is cocky and calls Kyouichi "Senpai" / "se-n-pa-i". -- waived: not a finding (positive note)
- [x] Daigo stays steady, Misato gentle, Komaki blunt. -- waived: not a finding (positive note)
- [x] Karasu is archaic and menacing. -- waived: not a finding (positive note)
- [x] Amano is crisp and adult. -- waived: not a finding (positive note)

### s022-1
- [x] s022-0661 / s022-0667 (`>>*`) - いまいち的を射んな (Daigo can't make sense of Kyouichi's vague warning) - This was flagged before and is still there. "That doesn't quite hit the mark" reads as Daigo calling the claim wrong, not as him failing to follow it. Right after "Girls don't interest that thing," it feels like a non-sequitur - `Hmm. I'm still not following you.` -- waived: ruled in line review (polish line 6: doubt, "doesn't quite hit the mark")
- [x] s022-0236 - 小蒔「へへへッ。」 - The English is "Heh heh.", but Komaki's same laugh at 0112 is "Hehehe". The laughs table only gives ヘヘヘ = Hehehe (for Kyouko) and えへへ = Ehehe (for Komaki). "Heh heh" sounds more like Kyouichi - `Hehehe.` -- fixed (0112 now "Heh heh" like 0236: Komaki's hiragana へへへ = house "Heh heh")
- [x] 0712 now reads "huge voice", so the joke with 0713 lands. -- waived: not a finding (positive note)
- [x] 0643 now has "Director" capitalised. -- waived: not a finding (positive note)
- [x] 1305 is now "Take good care of me~!!". -- waived: not a finding (positive note)
- [x] 1206 no longer says "Director" twice. -- waived: not a finding (positive note)
- [x] 1387 is now "Uh-huh...". -- waived: not a finding (positive note)
- [x] **NDS-only (`>>*`) lines:** all 11 fit in cleanly (0593, 0594, 0661, 0667, 0691, 0703, 0708, 0713, 0719, 0912, 1031). -- waived: not a finding (positive note)
- [x] **Callbacks kept:** -- waived: not a finding (positive note)
- [x] **Branches and reveals:** the Urami and Inugami branches stay consistent (student vs teacher at 0840 / 0849). Hirasaka gives nothing away early. -- waived: not a finding (positive note)
- [x] **Laughs:** match the table (Fujisaki フフフ(フ), Urami's ふ counts, Iwayama ひひ). -- waived: not a finding (positive note)
- [x] **Voices:** all match their style rows. -- waived: not a finding (positive note)

### s022-2
- [x] s022-1566 - いつもの日常… (narration, the only `>>*` line) - Reads fine into PS1 line 1567 "But that day was different." But the same phrase is "The same old days..." in the earlier telling of this memory at s022-1497. When the flashback replays, the wording changes. - Suggested EN: "The same old days..." (if a narration line needs to stand alone, "Just another ordinary day..." can stay). -- waived: ruled in line review (polish line 8: "Just another ordinary day...")
- [x] s022-1482/1529/1598 - くッ…くくくくく - Sagaya's laugh has five く after the first く, but the English has four "heh"s. Same in PS1. - "Heh... heh heh heh heh heh." (only if the polish pass tightens laugh counts). -- fixed
- [x] 1566-1624 replays 1497-1555 word for word. This is the game's branch or retry structure, not a continuity break. -- waived: not a finding (positive note)
- [x] Fujisaki: フフフッ = "Hee hee", as the Laughs table says. -- waived: not a finding (positive note)
- [x] Kyouichi calls her "Misato" while Sagaya says "Aoi", as in the Japanese. Both voices are consistent. -- waived: not a finding (positive note)
- [x] Sagaya's broken, creepy voice holds throughout. Fujisaki's speech on bullying keeps its force, and so does the cut-off "Kouji wouldn't have--!!" setup. -- waived: not a finding (positive note)

### s024-s026
- [x] s026-0198, s026-0233 - Kyouko: ヘヘヘッ - The text has "Heh heh", but the Laughs table (Kyouko ヘヘヘ) says "Hehehe". - "Hehehe. Well, you know." / "Hehehe, maybe." -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s026-0709 - Urami: うふふふふ～ (four ふ) - The text has only three "hee"s. The count rule gives four, and the same laugh at s026-0621 has four. - "Hee hee hee hee~" -- fixed
- [x] s026-0863 - Misato: えェ。でも… (answering Daigo's 何かいわれなかったか？, "did they give you trouble?") - "Yes. But..." sounds like they did say something hostile, which clashes with the "but they didn't look happy" that follows. The Japanese means "No, not really, but...". - "No. But..." -- fixed
- [x] s026-0246 vs s026-0464 - Kyouko: the same うふッ - It is "Hee." in one line and "Hee hee." in the other. - Use one of them in both lines (e.g. "Hee hee."). -- fixed (0246 now "Hee hee.")
- [x] s026-0753 - caption 目黒区鎧扇寺学園―――正門 - "Gaisenji -- Main Gate" drops "Academy" and Meguro. The dialogue does say "Gaisenji Academy, in Meguro Ward", so nothing is lost; restore only if it fits. - "Gaisenji Academy -- Main Gate" -- waived: D18, "Gaisenji Academy -- Main Gate" is 180 px (box 168)
- [x] s024-0063–0072 (Fujisaki's brother monologue): keeps her tough voice ("Nobody's got the right..."). "Onee-chan" matches 0059, and it flows into PS1 0071 and 0073. -- waived: not a finding (positive note)
- [x] s026-0279 (Kyouko): matches her voice. -- waived: not a finding (positive note)
- [x] s026-0305 (Kyouichi): matches his voice. -- waived: not a finding (positive note)
- [x] s026-0733 (Kyouichi's nervous promise to Urami): sets up her "If you lie, I'll curse you~". -- waived: not a finding (positive note)
- [x] s026-1015 (Shigure): keeps his formal, stiff voice. -- waived: not a finding (positive note)

### s028-1
- [x] s028-1147 - JP: 今度お見舞いに行こうと… (Misato is thinking of visiting someone in hospital; no name in the JP) - In English, "him" has nothing to refer to. The line before is only Fujisaki's "Oh--", and Reiji isn't named until 1151, so the player can't tell who Misato means for two lines. - "I was thinking of visiting Sagaya-kun in the hospital soon." -- fixed
- [x] s028-0411 (`>>*`) - JP: いらっしゃいませーッ (Kyouko, disguised as a nurse, greets them like a shop clerk) - The JP has ー, not ～, but the EN adds "~". The joke still works, because she is copying Takamizawa's drawl (0415, 0419, 0440). - Optional: "Welcome to our store!" -- waived: taste; the "~" copies Takamizawa's drawl (reviewer: the joke works)
- [x] s028-0893 - JP: 危ねェヤツだな、お前 (Kyouichi after the hero says he badly wanted to go with him) - "you're a weird one, pal" is softer than 危ねェ. That weakens the running gag from 0187/0188 ("So you're into that kind of thing"). - "Whoa, you're a dangerous one, pal." -- waived: taste; "weird" carries the running gag (危ねェ is not literal danger here)
- [x] All 14 NDS-new (`>>*`) lines read on from the lines around them in the same voice: Shigure 0068; Kyouko's nurse disguise 0420, 0526, 0547; Daigo 0456, 1578; Kyouichi 0914; Fujisaki 1124; the flashback lines 1313, 1326. -- waived: not a finding (positive note)
- [x] The "out of juvie after all" line (0874/1051/1235) fits Daigo's earlier suspicion (0263, 0795). The flashback later supports it: arrest warrant, police take Magatsu away, "two years ago" in 1408 and 1582. -- waived: not a finding (positive note)
- [x] The transfer details agree: Kyouichi says first year (0939/0940), Misato says five days after the entrance ceremony (1183). -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Shigure ("you lot", Wahahaha), Komaki/Misato/Daigo address terms, Umon, Takamizawa ~, Magatsu's crude speech. -- waived: not a finding (positive note)
- [x] Hirasaka is introduced again in 1264–1278 because the hospital visit is an untaken branch, not a continuity break. Nothing about her is given away early. -- waived: not a finding (positive note)

### s028-2
- [x] The part has no `>>*` lines. All 46 lines are PS1 English. -- waived: not a finding (positive note)
- [x] It carries on cleanly from s028-1. Daigo thanks the group, then they set off for the abandoned building. -- waived: not a finding (positive note)
- [x] Misato's lines at s028-1595 to 1601 look like branch replies to one prompt. They read fine as alternatives. -- waived: not a finding (positive note)
- [x] "lucky blunder" at s028-1604 (怪我の功名) fits the trip that turns up something useful. -- waived: not a finding (positive note)
- [x] s028-1617 says "He probably turned them to stone". The Japanese has no subject, but s028-1 already establishes that Magatsu turns people to stone, so it gives nothing away early. -- waived: not a finding (positive note)
- [x] Laughs follow the table: Daigo はははッ = "Hahaha!", Magatsu クックックッ = "Heh heh heh". -- waived: not a finding (positive note)
- [x] Magatsu's crude "I ain't changed" fits him. "Long time no see, Daigo" keeps their shared past. -- waived: not a finding (positive note)
- [x] The horror of the stone women and Misato's "Komaki too...!?" land as strongly as the Japanese. -- waived: not a finding (positive note)

### s030-s036
- [x] **Laughs that break the laugh table or each other (PS1 lines):** -- fixed (s030-0153 "Heh heh" = 0040, s032-0356 "Ehehe", s032-0154 "Ehehehe.", s034-0007 "Hahaha..."); s032-0325/0329 Kyouko's hiragana へへへ keeps the house "Heh heh"
- [x] s032-0576 (>>*) - a stray narration fragment 「た。」 - shown as "..." between two of Sayo's lines. If this box really shows in game, "..." is harmless, but it may be leftover junk. - Check it in game; keep "..." or remove the line. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s032-0001 - caption 桜塚高校―――放課後 - "Sakurazuka" on its own doesn't say it's a school (it's Sayo's school; Shirou teaches in Shinagawa). - "Sakurazuka High -- After School". -- waived: D18 (ruled, polish line 47: 192 px > 168 px box)
- [x] **New NDS lines (>>\*):** all 22 read on from the PS1 lines around them, in the same voice: -- waived: not a finding (positive note)
- [x] **Reveals:** Sayo's link to Shirou stays hidden until s034-0456 "Nii-san". The early hints (s034-0178 "Sayo", s034-0180 "our research") match the Japanese. -- waived: not a finding (positive note)
- [x] **Names and terms:** -- waived: not a finding (positive note)
- [x] **Maria:** "Fufufu" throughout, and "I" for センセイ. -- waived: not a finding (positive note)

### s038-1
- [x] **s038-1599** - 小蒔 「…なんてねッ」 - Not fixed since the last review. "kidding!" says Komaki isn't serious, but she does want to read the hero's copy. Suggested EN: "thinking I'll just read {pr03}'s copy, or something! Ehehe." -- waived: なんてね = "kidding"; the line is faithful (waived in d38cd6b)
- [x] **s038-0546** - 京一 「あははははッ」 (four は) - "Ahahaha!" breaks the laugh table's "count kept" rule. Komaki's identical laugh at 0305 and 1008 is "Ahahahaha!". Suggested EN: "Ahahahaha!" -- fixed
- [x] **s038-0962, 0979, 0982, 0985, 0987, 0992** - 裏密 「うふふふふ～」 (four ふ) - These are "Hee hee hee~", but the table says one hee per ふ above three. Her 3-ふ laugh (0975) is also "Hee hee hee~", and her 5-ふ laugh (0965, 0972) is five hees, so the 4-ふ ones fall short. Suggested EN: "Hee hee hee hee~" -- fixed
- [x] **s038-1497, 1502, 1540, 1545, 1570** - 杏子 「へへへッ」 - These are "Heh heh". The glossary gives Kyouko's へへへ as "Hehehe". Suggested EN: "Hehehe". -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] **s038-1117** - 京一 「へへへッ、まァね。」 - "Heh heh". He says the same へへへッ two lines later at 1119 as "Heh heh heh.", and also at 0044 and 0300. Suggested EN: "Heh heh heh, you could say that." -- fixed
- [x] 0318 "Let's see--" -- waived: praise note, not a finding
- [x] 1536 "What's that supposed to mean?" -- waived: praise note, not a finding
- [x] 0850 "What?! A swiiimsuit?!!" -- waived: not a finding (positive note)
- [x] 0874 "I'll be good and never swing my sword at the pool again!" -- waived: not a finding (positive note)
- [x] 1136 "Yes..." -- waived: praise note, not a finding
- [x] Misato's うふふ is now "Hee hee" all chapter. -- waived: not a finding (positive note)
- [x] Sayaka is sweet and speaks of herself as "Sayaka", as in the JP. -- waived: not a finding (positive note)
- [x] Kyouichi's meek idol-fan switch at 0874 now lands as a joke. -- waived: not a finding (positive note)
- [x] Daigo's scolding (0863–0867) connects smoothly. -- waived: not a finding (positive note)
- [x] Fujisaki at 0903 keeps her teasing voice. -- waived: not a finding (positive note)

### s038-2
- [x] s038-1698/1699 - 体型は人間に近いけど、魚と蛙を融合したような不気味な怪物 - "it was built close to a human" sounds stiff when spoken. - "its body was almost human, but it looked like a fish fused with a frog-- / a creepy monster." -- fixed
- [x] s038-1744 - 如月君を追うことにするわ - "tailing" makes Kyouko sound like she's literally following him. She means she'll keep digging into him, which matches 1740 (少し調べてみた). - "I'm going to keep digging into Kisaragi-kun a little longer." -- fixed
- [x] s038-1904 - 確かに、人が犯した罪は重いかもしれない… - Opening with "Sure" is a bit flip for Daigo's steady voice when he answers Mizuki seriously. - "Granted, the sins people have committed may be heavy..." -- fixed
- [x] s038-1607/1608 - {pr02}が遠野の新聞を、買うか買わないかで、もめてるんだが - The split reads awkwardly: "arguing over Tohno's paper-- / whether to buy it or not." - "Right now, {pr02} and Tohno are arguing over her paper-- / whether {pr02}'ll buy it or not." (Check that this fits the row width.) -- waived: reworded in d38cd6b; reads fine
- [x] The chapter has no `>>*` lines, so all of it is PS1 English. -- waived: not a finding (positive note)
- [x] 1916–1969 repeat 1812–1865 word for word. It's an alternative branch path, not a continuity break. -- waived: not a finding (positive note)
- [x] Mizuki is tagged 男の声 until 1865, so the reveal holds. Komaki's "I've heard it somewhere" works as the callback. -- waived: not a finding (positive note)
- [x] Everyone addresses each other consistently: Anko-chan (Misato), Anko (Komaki), Tohno (Daigo), Sakurai-chan (Kyouko). -- waived: not a finding (positive note)
- [x] The Sakuma beat keeps its menace. Komaki's quiet-then-shouting anger (1816–1818) comes through. -- waived: not a finding (positive note)
- [x] The Daigo ghost-scare gag lands: "behind youuu" → "City Hall" → "why, you...". -- waived: not a finding (positive note)
- [x] Mizuki stays elevated and archaic throughout. -- waived: not a finding (positive note)
- [x] The laughs follow the table. Mizuki's フフフ is "Heh heh heh". Kyouko's hiragana へへへ as "Heh heh" matches how the rest of the script renders it. -- waived: not a finding (positive note)

### s040-s042
- [x] s040-0117: 父なるダゴンの復活よ. The line continues the previous one ("its goal can be only one thing--"), but it starts with a capital T. Suggested EN: "the resurrection of their master, the god Father Dagon..." -- fixed
- [x] s040-0328/0329: なんか、久しぶりだよな。/ こんな風に… "Feels like it's been a while, huh. / Feeling like this..." uses "feel" twice and the join reads clumsily. Suggested EN: "It's been a while, huh..." / "since I felt like this..." -- fixed (0329 "Being like this...")
- [x] s040-0493: へへへッ、わりィわりィ. Kyouichi's へへへッ is "Heh heh heh" everywhere else in the chapter (0322, 0326, 0477, 0533), but "Heh heh" here. Suggested EN: "Heh heh heh, sorry, sorry." -- fixed
- [x] s042-0068/0069: Daigo's よし… is "Good...", which sounds stiff after the hero agrees to retreat. Suggested EN: "All right..." -- fixed
- [x] s042-0128: Komaki's ヘヘヘッ is "Heh heh", which reads as smug. Her table laugh is えへへ = "Ehehe"; ヘヘヘ = "Hehehe" is only listed for Kyouko. Suggested EN: "Hehehe." -- waived: Komaki's katakana ヘヘヘ is "Heh heh" in all 3 lines (one spelling per character)
- [x] s040-0220: Amano's line carries the 如月 (Kisaragi) speaker tag. -- waived: speaker tag comes from the JP data (tags follow the Japanese)
- [x] s040-0677 (`>>*`): ドイン（京一・怒・夏）, a stray dev label shown as "Doin (Kyouichi, Anger, Summer)". Still waiting on an in-game check that the player never sees it. -- waived: garbled JP fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **Terms:** Deep Ones/Innsmouth, Gate of Yomi/Demon Gate, Kidou Gate, Kidou Five and Gehou match the glossary. -- waived: not a finding (positive note)
- [x] **Hisui/Tobimizu:** the setup in Amano's scene is paid off in Kisaragi's later explanation. -- waived: not a finding (positive note)
- [x] **Callbacks:** the Tohno/Anko jokes land, and Misato's guilt over Hirasaka-san is kept. -- waived: not a finding (positive note)
- [x] **Mizuki:** the Baudelaire verse is intact, his laugh is "Heh heh heh", and his collapse into "into the sea..." keeps its force. -- waived: not a finding (positive note)
- [x] **Voices:** Misato's grief beat and the Maria flashback keep their weight. Every voice stays on its style-reference row. -- waived: not a finding (positive note)
- [x] **Reveals:** Kozunu's name appears in Suikaku's dying cry, and the Japanese names him there too, so nothing is given away early. -- waived: not a finding (positive note)

### s044
- [x] 0932 (Kyouichi): "Who's sulking? I'm not some brat." -- waived: not a finding (positive note)
- [x] 1338 / 1408: "HAAA--!!" -- waived: not a finding (positive note)
- [x] 1342 / 1412: "<Power> of wind?" -- waived: not a finding (positive note)
- [x] 1353: the orphan fragment, "...else you want to ask?" -- waived: not a finding (positive note)

### s046-s048
- [x] **s046-0353** - (narration) `尅I択`: the extracted Japanese looks garbled, probably 選択 "choice" - "Choice" sits as a narration line between two copies of Komaki's "Which way should we try this time?" (0352/0354). If it shows as a text box rather than a menu header, it breaks the scene's flow - check that it renders as a choice-menu label; if it shows as a box, use "Which way?" or leave it blank. -- waived: garbled JP fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **s048-0001** - 頭に響く声 ウオオオオッ―――。 - "Uooooh--." has a stray period after the dash; s048-0005 uses "Uooooh." - suggested EN: "Uooooh--". -- waived: D33 (JP ―――。 = "--.")

### s052-s054
- [x] **s054-1387 (>>\*)** - お前は、先にジジイのとこへ行けッ - The line before (1386) speaks to Gankaku, so a bare "You go on ahead" briefly reads as aimed at him. Komaki's reply at 1389 clears it up. - `Komaki, go on ahead to the old geezer's place!` -- fixed
- [x] **s054-0586 / s054-0779** - caption 真神学園―――新聞部部室 - Still "Magami -- Newspaper Club", without "Academy" (carried over from the earlier review). If it's not a width limit: - `Magami Academy -- Newspaper Club` -- waived: D18, "Magami Academy -- Newspaper Club" is 192 px (box 168)
- [x] **Captions s054-0685, 1207, 1235, 1272, 1275, 1290** - Other captions put spaces round the dash ("Toshima Ward -- Mejiro Fudou", "Setagaya Ward -- Meao Fudou"); these don't ("Kita Ward--Kisaragi Antiques", "Shinjuku Ward--Central Park"). - Use ` -- ` in all of them. -- waived: D18, the spaced forms are 180 px (box 168); tight "--" as s166-0121
- [x] **Urami's laughs vs the glossary's Laughs table** (one "hee" per ふ): -- fixed (Urami recounted game-wide)
- [x] **s054-0267 / 0339 vs 0286** - Kyouichi's へへへッ is "Heh heh" at 0267/0339 and "Heh heh heh" at 0286. - Pick one. -- fixed (all "Heh heh heh", Kyouichi's usual へへへ)
- [x] **s054-0577 / 0889** - Kyouko's へへへッ is "Heh heh"; the Laughs table gives "Hehehe" for her ヘヘヘ. Applies if the kana is the same. - `Hehehe` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] **s054-1240** - "Geez" here; "Jeez" everywhere else (0092, 0264, 0888, 1125). - `Jeez, use your head a little more...` -- waived: Jeez/Geez same word, mixed game-wide; taste
- [x] Fixed: 1313 (now "What if our friends keep falling..."), 1388 ("We'll hold this guy off."), 0997/1002 ("Guess I got the wrong idea..."), 1543/1604 ("This one comes with me to Lord Kozunu."). -- waived: not a finding (positive note)
- [x] 0966/0979: both lines now say "Fufufu", per the D25 Maria ruling. -- waived: not a finding (positive note)
- [x] Captions 0586/0779: still open (above). -- waived: D18, as above ("Magami Academy -- Newspaper Club" is 192 px, box 168)
- [x] The s052 opening and the s054-0420 flashback match. -- waived: not a finding (positive note)
- [x] Daigo's "what is this <Power> for" (0009) is called back at 1331/1333. -- waived: not a finding (positive note)
- [x] Hakuga = Ryuuzan: set up at 0109/0112, glossed at 1194. -- waived: not a finding (positive note)
- [x] Kisaragi's hint (0656-0659) pays off at 0744. -- waived: not a finding (positive note)
- [x] Urami's reading (four beasts, a forest where butterflies dwell, a slender blue tree) pays off at 1168-1197. -- waived: not a finding (positive note)
- [x] Ryuu (若い男) has his Kansai voice; Gankaku's pidgin is consistent. -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Kyouichi, Komaki, Misato, Kyouko, Urami, Kisaragi, Amano, Maria, Inugami and Ryuuzan. -- waived: not a finding (positive note)
- [x] The new (>>\*) lines 1125 and 1387-1388 fit their speakers and read on. -- waived: not a finding (positive note)

### s056-s064
- [x] **s060-0436** - そう。 (Misato's reply to マリィのトモダチ) - "Right." reads oddly as a reply to "Marie's friend...". - "I see." -- fixed
- [x] **s058-0099** - えへへへッ (Komaki) - The laugh table gives えへへへ as "Ehehehe", but the line has "Eheheheh". - "Ehehehe." -- fixed
- [x] **s062-0141, s062-0146** - もうッ / まったく (Komaki) - These say "Jeez", but she says "Geez" in s060-0245 and s060-0309. - Use "Geez" in all four. -- waived: Jeez/Geez same word, mixed game-wide; taste
- [x] **Stray punctuation after `--`** (PS1 lines, for the polish pass): -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] **s062-0397** - (narration) copy of Raikaku's line - It still shows with no speaker name. This comes from the Japanese tag, not the translation; it's only a note for QA. -- waived: JP narration tag, QA note only

### s066-s068
- [x] **s068-1157** (`>>*`): still mojibake JP (`№墲ｹだな。`) tagged `(narration)`. The EN is "That's an unusual pair.", so if the box plays it has no Inugami name. It sits in the duplicate hallway block (same text as 1088). Check whether it can play before spending time on it; this is unchanged from the earlier review. -- waived: stray record in the duplicate hallway block, same class as the garbled-lines item (polish line 18)
- [x] **s068-0566** (`>>*`, 若い僧侶 はははッ): "Ha ha" uses the spaced laugh, which the glossary laugh table keeps for Higa and Liu only; everyone else gets the joined form. Suggested EN: "Hahaha, don't say that. It's for the young lord's great wish." -- fixed
- [x] 0141 is now "What do you mean, laid-back?!" -- waived: not a finding (positive note)
- [x] 0775 is now "Good question..." -- waived: not a finding (positive note)
- [x] 0502 is now "...You're right." -- waived: not a finding (positive note)
- [x] 0628 is now "You've got some nerve..." -- waived: not a finding (positive note)
- [x] 0580–0582 now read "turn a blind eye? / To those slain… / To those hunted…" -- waived: not a finding (positive note)
- [x] 0584 is now "With us, the Kidoushuu--" -- waived: not a finding (positive note)
- [x] s066-0186 is now "{pr00}--" -- waived: not a finding (positive note)

### s070-s072
- [x] **s070-0060**: あの人は… ("that person is…"). The line before says "Let me talk to him...", so "That person is..." reads stiff after it. Suggested: "He's..." -- fixed
- [x] **s072-0067**: Kyouichi's へへへッ (three へ) is "Heh heh." The laugh table's count rule gives three. Suggested: "Heh heh heh." -- waived: set in the 2026-12-13 story pass (polish line 40: s072-0067 "Heh heh.")
- [x] **s072-0097** (`>>*`): 真相が明らかになる日は…来ないのかもしれない. "The day ... may never come" sits right after "comes to light", so "come" appears twice. Suggested: "the truth may never come to light, not in all eternity." -- fixed
- [x] **s070-0008 / s072-0063**: ああ――― / {pr00}―――. Both end in "--." and the stray period after the dash looks off. Suggested: "Yeah--" / "{pr00}--" -- waived: D33 (JP ―――。 = "--.")
- [x] **s070-0015**: caption 等々力不動御堂内. "Todoroki Fudou -- Hall" splits the name oddly. Suggested: "Todoroki Fudou Hall -- Inside" -- waived: D18, "Todoroki Fudou Hall -- Inside" is 180 px (box 168)

### s074-1
- [x] s074-0138, s074-0352 vs s074-0372, s074-0780, s074-0791, s074-1222, s074-1422. JP: まったく / もうッ. Komaki's exasperation is spelled "Jeez" in two lines and "Geez" in five. The glossary has no ruling on this. Suggested EN: pick one spelling for Komaki, e.g. "Geez" in all of them, and add the ruling to the glossary. -- waived: Jeez/Geez same word, mixed game-wide; taste (no glossary ruling)
- [x] s074-0526, s074-1432 vs s074-0534. JP: Misato's きゃッ. It reads "Eek!" twice but "Kyah!!" once. Suggested EN: "Eek!!" at 0534. Polish only. -- fixed
- [x] Daigo stammers. -- waived: not a finding (positive note)
- [x] Urami keeps her "~". -- waived: not a finding (positive note)
- [x] Kyouichi teases. -- waived: not a finding (positive note)
- [x] Hinano says "-sama" and "Nee-sama", as she does to Komaki. -- waived: not a finding (positive note)
- [x] "Out of juvie" matches s028. -- waived: not a finding (positive note)
- [x] Yukino's "Majin Academy" matches the glossary. -- waived: not a finding (positive note)
- [x] The laughs follow the table: Jill "Hee hee hee", Mizuki "Heh heh heh", Misato's ふふふ "Hee hee". -- waived: not a finding (positive note)
- [x] The repeated Mizuki and Kisaragi blocks are alternative branches, not errors. -- waived: not a finding (positive note)
- [x] Misato's sense that she lived in Kyoto long before she was born is in the Japanese, so it isn't an early reveal. -- waived: not a finding (positive note)
- [x] The setup of Kyouichi's "plan" and Urami's "trap" pays off at 0330. -- waived: not a finding (positive note)

### s074-2
- [x] s074-1583 - 美里 ]月日が流れるのが、あっというまだったわ… (the same Japanese as s074-1580, with a leftover `美里 ]` tag at the front) - This is the only `>>*` line in the file. The same Japanese is translated "The months just flew by..." at 1580 but "The time went by in the blink of an eye..." here. The line repeats 1580 and leads into the same 1584/1585 lines, so it should read the same. The `Misato ]` prefix mirrors the Japanese and is probably a dummy or unused line, but it would show up if the game ever displays it. - suggested EN: `Misato ]The months just flew by...` -- waived: garbled JP tag, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] Aoi's flashback montage (Umon/Karasu, Fujisaki/Sagaya, Amano and the crows) stays coherent. -- waived: not a finding (positive note)
- [x] Karasu's archaic speech, Umon's "the great Raito Umon" voice and Fujisaki's grief beat (1596–1597) all keep their force. -- waived: not a finding (positive note)
- [x] Nothing gives a later reveal away. -- waived: not a finding (positive note)

### s076-s078
- [x] **s076-0535** (女風呂か男風呂が覗けるはず): "little windows there... that looks into" doesn't agree. Suggested: "...that look into either the women's bath or the men's..." -- fixed
- [x] **s076-0631** (はッはッはッ, Kyouichi): "Ha ha ha." breaks the laugh table, which gives Kyouichi the joined spelling. Suggested: "Hahaha. You guys should've come along." -- fixed
- [x] **s076-1027** (美里 そうね…): "Well..." followed straight by 1028's "Well then, let's go" sounds clumsy. Suggested: "I suppose..." (0439 has the same pattern, "Yes... / Well..."). -- fixed ("I suppose so...")
- [x] **s076-0391** (美里 そうよね…, agreeing with the hero): "That's right..." reads as if she agrees with the old woman's "you wouldn't understand". Suggested: "You're right..." -- fixed
- [x] **s076-1182** (あれはァァァ―――ッ！！): "That'sssss--!!" looks like a typo. Suggested: "Is thaaat--!!" -- fixed ("Thaaat's--!!", also the twin s076-1226)
- [x] **s078-0054** (`>>*`, 大切なものを護りたいって想いは、なにより強い力だからな): the line is fine but a bit stiff for Kyouichi, and it loses the だからな tone. Suggested: "'Cause wanting to protect what matters to you--that's the strongest power there is." -- fixed ("'Cause wanting to protect...")

### s080-1
- [x] **Urami's laugh counts (0113, 0124, 0127, 0136, 0139)** - The laughs-table rule (one "hee" per ふ) isn't followed in these lines: -- fixed (Urami recounted game-wide)
- [x] **s080-0228** - 少女の声 (this is Yukino) はははッ. The laughs table gives Yukino the joined form ("Hahaha"), but the line has the spaced "Ha ha ha!", which the table reserves for Higa and Liu. - Suggested: "Hahaha! That's all you ever think about, huh?" -- fixed
- [x] **s080-1224** - チンピラＢ 「くくく…、けけけけけ…。」 is "Heh heh heh... Keh heh heh heh heh...". The table has ケケ/ケケケ = "Keke/Kekeke" for thugs. - Suggested: "Heh heh heh... Kekekekeke..." -- fixed
- [x] 0469: the yakisoba bribe leads into the 500 yen at 0472. -- waived: not a finding (positive note)
- [x] 0760, 0768, 0776: Komaki reads the fortune slips in her own voice. -- waived: not a finding (positive note)
- [x] 0850 and 0853 both read on. -- waived: not a finding (positive note)
- [x] 1024 → 1025: "love, courage and friendship------ / and justice!" reads on. -- waived: not a finding (positive note)
- [x] 1119 now follows "Yeah, you're right." cleanly. -- waived: not a finding (positive note)
- [x] 1284 continues 1265 ("forgot to tell you something important"). -- waived: not a finding (positive note)
- [x] Urami's "~", Hinano's formal speech, Yukino's tomboy talk (the だぜ → "man" joke works), the Rangers' ham, Marie's simple English, Kyouichi's slang and Daigo's steady tone. -- waived: not a finding (positive note)
- [x] Amano's friend, who is a woman, is waiting for her (0294) and Maria's friend left early for work (1176–1177): the link between them stays implied. -- waived: not a finding (positive note)
- [x] Urami's "bamboo, dragon and oni" prophecy → Daigo's "It couldn't be..." (0209–0211). -- waived: not a finding (positive note)
- [x] Kyouichi's hints that he might leave (1149–1165). -- waived: not a finding (positive note)
- [x] The Rangers' setup → the fight in the back alley. -- waived: not a finding (positive note)

### s080-2
- [x] s080-1510 (the only `>>*` line) - JP is a stray narration piece, `　　　　戻ってきたみたいだしねッ。` ("…looks like they've come back!"). It is a leftover copy of the end of s080-1433, and the block after it (1511+) repeats the staff-room scene, so the player probably never sees it. - The English adds "besides," which is not in this piece: それに is in s080-1432, already translated as "And------". It also starts with a lowercase letter, and its wording doesn't match the line it copies ("looks like the other two are back too!"). If it ever showed, it would read as a broken sentence. - Suggested EN: `looks like they've come back!` (or the s080-1433 wording, if the extra words fit). -- waived: ruled in line review (polish line 13); stray tail, none shows in game (polish line 18)
- [x] Kyouko 1413–1426 carries on from s080-1 (the "Miss Kyouko Tohno" sentence is split across two lines and still reads on). Her voice stays sassy. -- waived: not a finding (positive note)
- [x] Inugami's branch replies stay dry and gruff: "Hmph", "you lot", "greenhorns". -- waived: not a finding (positive note)
- [x] Maria: "Fufufu" in every line, follows D25. The センセイ line becomes "I". -- waived: not a finding (positive note)
- [x] Misato: "Hee hee" for うふふ, follows the laugh table. -- waived: not a finding (positive note)
- [x] Kyouichi and Daigo stay in their usual voices. -- waived: not a finding (positive note)
- [x] No continuity breaks between branches and no late reveals given away. -- waived: not a finding (positive note)

### s082-s084
- [x] s082-0142 (醍醐: 龍……！？, a line new to the NDS port) - Daigo works out the riddle "the dragon in the bamboo grove": the 龍 (dragon) in 龍山 points to Ryuuzan. English players don't know that "Ryuu" means dragon, so Komaki's jump to "Grandpa Ryuuzan!!" two lines later rests only on the bamboo grove. Still readable. - suggested EN: `A dragon... "Ryuu"...!?` -- fixed

### s086-1
- [x] **s086-0263**: JP is Maria's えェ… ("yes"), followed by "as long as you understand, that's fine". Problem: the EN "No..." contradicts the next line. Suggested EN: "Yes..." -- fixed
- [x] **s086-0389**: JP is the thug's けけッ. Problem: the laugh table gives thugs "Keke", and the same thug says "Keke" at 0011, but here it's "Heh heh!" Suggested EN: "Keke! Let's get 'em!" -- fixed
- [x] **s086-1326**: JP is 一番弟子, a callback to 0824. Problem: 0824 has "number-one disciple" and 1326 has "number one disciple", so the callback is spelled two ways. Suggested EN: "He's my precious... number-one disciple, after all." -- fixed
- [x] **s086-0102**: This PS1 line sits right after the new NDS line 0101. Problem: "who couldn't walk, who always listened" is clunky. The seam itself reads fine. Suggested EN: "and a girl in the hospital who couldn't walk, but always listened to Sayaka-chan's songs," -- fixed
- [x] **s086-1087**: JP is Kyouko's ふッふッふッ. Problem: the laugh table only covers フフフ for Kyouko ("Hee hee"). "Heh heh heh" suits the scheming beat, so this needs a ruling more than a fix. Suggested EN: keep it, or "Hee hee hee" for the table. -- waived: ふッふッふッ is not in the Laughs table; "Heh heh heh" suits the scheming beat (reviewer: keep)
- [x] **The one NDS line (s086-0101):** it follows on from 0100, and Kyouichi's voice holds. -- waived: not a finding (positive note)
- [x] **Callbacks:** Kirishima's promise to protect Sayaka comes back at 1310 and 1376, and "ordinary girl" comes back at 0646 and 0938. Urami's eight-headed serpent leads into the Orochi explanation. "Kyouichi-senpai" is set up at 0737 and teased back at 1034. -- waived: not a finding (positive note)
- [x] **Jokes:** the ヘンタイ pun becomes "terrier" and still lands. The Christmas and New Year's joke works. -- waived: not a finding (positive note)
- [x] **Late reveals:** none given early. The Kansai-dialect stranger is hinted at only as far as the Japanese does. -- waived: not a finding (positive note)

### s086-2
- [x] s086-1504/1505 (and the repeat in the other branch) - 僕の――――――、 / カラスの王様は――― - "My------" / "King of the Crows--": when you read them together, the possessive is left hanging before a capitalised title. - "Where is our king? My------" / "my King of the Crows--". -- waived: taste; reads as one interrupted "My------ King of the Crows--", title keeps its capitals
- [x] s086-1532/1534 (and 1613/1615) - あの方の創る獣の王国 … あの方の王国 - "that person" is flat. あの方 is reverent, and the teacher is in awe of someone. - "The kingdom of beasts that HE will create------" … "his kingdom--", or "The kingdom of beasts my master will create------". -- waived: あの方 is plain (no emphasis dots); the s062 "MASTER" ruling covers あ・の・お・方 only
- [x] The file has no `>>*` (NDS-new) lines. Everything is reused PS1 English. -- waived: not a finding (positive note)
- [x] Lines 1603–1680 repeat 1522–1599 word for word. These are alternative branches, so I didn't flag them. The repeated Iwayama prompt at 1483–1488 is the same kind of thing. -- waived: not a finding (positive note)
- [x] Voices hold all chapter. Daigo is steady ("No idea...", "saving her comes first!!"). Komaki stays bubbly ("C'mon"-style lines, "Sayaka-chan"). Kyouichi stays brash. Iwayama is bossy and flirts with the boys (1478). Takamizawa keeps "Director~" (院長先生 = Director, per the glossary). Maizono is soft and calls Komaki "Sakurai-san". Aoi is polite and says "Karasu-kun". -- waived: not a finding (positive note)
- [x] Names and terms match the glossary: Serpent Spirit's "ki" (氣); "Ves... sel...?" (器), which the Japanese states itself, so it gives nothing away early; Tatewaki; Karasu; `<Power>`. -- waived: not a finding (positive note)
- [x] Thug laughs match the laugh table: Kekeke and Hyahyahya. -- waived: not a finding (positive note)
- [x] The Karasu flashback (1508–1511) reads straight on into the crow-teacher's lines. Daigo's "he's already lost his <Power>" keeps the callback to the earlier chapter. -- waived: not a finding (positive note)

### s088-s090
- [x] **s090-0115 (`>>*`, narration)** - JP `黷驍ﾈよ、 / 全ては―――これからさァ。` is mojibake. Its bytes are s090-0113's "忘れるなよ…" read starting at the second byte of れ (EA 82 / E9 82 / C8 / 82 E6), so the pointer lands mid-string and is probably an orphan fragment. The EN "Don't you forget... this is only--the beginning." is a fine echo of Tatewaki's line. Problem: it is tagged as narration, so if the game shows it, it appears with no speaker and repeats 0113. Suggested: keep the EN. Check whether the line can be reached in game; if it shows, it should read as Tatewaki's voice, not narration. -- waived: garbled JP fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **s090-0074** - 霧島《アイツ》が見たら、きっと喜ぶぜ - "That guy" has no antecedent. The line before is about Sakuragaoka, and the last man named was Tatewaki, so it's ambiguous. The ruby base names Kirishima. Suggested: "Kirishima'd be thrilled to see it, I bet." -- waived: ruby reading overrides the term (glossary; waived before, polish.md line 49)
- [x] **s088-0022** - 俺様が、お前を護ってやるよ - "I'll protect you." drops the 俺様 emphasis. That emphasis sets up the contrast with "coward Kirishima" in 0021 and Kirishima's "I'd protect you, no matter what" in 0080. Suggested: "I'm the one who'll protect you." -- fixed
- [x] **Kirishima → Moroha:** Kyouichi calls him "Kirishima" in s088-0006 and switches to "MOROHA!!" in s088-0097. "Moroha" carries through s090-0096 and s090-0107. -- waived: not a finding (positive note)
- [x] **Who did the most today:** Kyouichi claims it in s090-0034, then hands it to Moroha in 0092, with "next time the spotlight's mine" in 0095. -- waived: not a finding (positive note)
- [x] **"Don't get carried away":** used by Kyouichi in 0033 and by Komaki in 0068. -- waived: not a finding (positive note)
- [x] **Beast line:** Tatewaki's line (0015-16) matches Komaki's quote of it in 0026. -- waived: not a finding (positive note)
- [x] **Sakuragaoka:** the stop mentioned in 0071 comes back in 0099-0100, then the Director's "loving care" gag in 0103-0104. -- waived: not a finding (positive note)
- [x] **Voices:** match the style reference for Kyouichi, Daigo, Komaki, Misato, Kyouko, Inugami, Urami (~), Takamizawa (~), Iwayama, Arisa and Sayo. Laughs follow D36: Iwayama's ひひ is "Heh heh", Arisa's katakana フフフ is "Heh heh" and her うふふ is "Hee hee". -- waived: not a finding
- [x] **Reveals:** "THAT BASTARD" hints at whoever is behind Tatewaki without naming him. -- waived: not a finding (positive note)

### s092-1
- [x] **s092-0987 / 1286 / 1346**: the captions start with 豊島区―――. Problem: still not the same as 0001 ("Toshima Ward -- Ikebukuro"). 0987 and 1286 drop the ward, and 1346 says "Toshima --". Suggested EN: `Toshima Ward -- Ikebukuro East Exit` / `Toshima Ward -- Minami-Ikebukuro Park` / `Toshima Ward -- Abandoned House` -- waived: D18, the Ward forms are 192-216 px (box 168)
- [x] **s092-0702 / 0793**: 裏密「うふふふふ～」 has four ふ, but the EN "Hee hee hee~" has three hees. The glossary's Urami rule gives one hee per ふ. Suggested EN: `Hee hee hee hee~` -- fixed (Urami recounted game-wide)
- [x] **s092-0803**: 裏密「うふ、うふふふふふふふ～」 has seven ふ after the comma, but the EN has six hees, one short of 0724 with the same laugh. Suggested EN: `Hee, hee hee hee hee hee hee hee~` -- fixed (Urami recounted game-wide)
- [x] **s092-0050**: 杏子「へへへ…」 is "Heh heh...", but the glossary has Kyouko's ヘヘヘ as "Hehehe". Suggested EN: `Hehehe... Make sure you read it.` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] The earlier Minors at 1328 (cemetery), 0630 (capital letter), 0299/0303 (Ehehe), 0886 (Really!!) and 0193 (there are) are all fixed. -- waived: not a finding (positive note)
- [x] The NDS lines (0020, 0095, 0159, 0164) still read on cleanly from the PS1 lines around them. -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Ryuu's Kansai, Urami's "~", Kirishima's "Kyouichi-senpai", and Daigo's fear of ghosts at 1220–1221. -- waived: not a finding (positive note)
- [x] The two puns, ツイてる (0752–0753) and 憑いてる/付いてる (0795–0796), both work in English. -- waived: not a finding (positive note)
- [x] Amano's turn sets up the possession reveal without giving it away early ("That is... if you're human."). -- waived: not a finding (positive note)

### s092-2
- [x] s092-1410, s092-1419 - ふふふ… (Amano, possessed) - The laugh table gives hiragana ふふふ as "Hee hee". The Amano row lists only katakana フフフ = "Hee hee hee", so this is a gray area. Earlier, at s092-1369, フフフ was rendered "Hee hee hee", which matches what these lines use. Suggested EN: keep "Hee hee hee..." for consistency with 1369, or use "Hee hee..." if the table is read strictly. -- fixed ("Hee hee...": hiragana ふふふ = house "Hee hee"; Amano's row is katakana フフフ)
- [x] s092-1412 - ふふふふ… (4+ ふ) - The table gives "Hee hee hee", but the line has four hees. Suggested EN: "Hee hee hee... this way------." -- fixed (also the twin s092-1345)
- [x] The new NDS lines (1385, 1387) fit the crude, gloating Man's Voice and read cleanly into 1386 and 1388. -- waived: not a finding (positive note)
- [x] 憑依師 = "possessor" follows the glossary. -- waived: not a finding (positive note)
- [x] The repeated block 1394–1400 is alternative branches, so it isn't a fault. -- waived: not a finding (positive note)
- [x] Amano's possessed speech is formal and menacing, and Komaki's "not like you" beat lands. -- waived: not a finding (positive note)
- [x] Kyouichi keeps "Eri-chan" all chapter. -- waived: not a finding (positive note)

### s094-s096
- [x] s094-0776 - `し、` (stray fragment that only this narration line carries) - English "and," shows as its own narration box between two copies of "so for now, just this once... okay?" (0775/0777). The Japanese fragment is just as meaningless, but in English it reads like a mistake. If the build actually shows this box: suggest leaving it empty, or "...", to match the native leftover. -- waived: stray JP fragment (し、), same class as the garbled-lines item; the JP is just as broken
- [x] s094-0446/0737, 0447/0738, 0466/0772 - the same Japanese line in parallel branches - each pair is translated differently ("What a dramatic guy." / "He sure is dramatic..."; "Still, I have no objection either." / "Well, I've got no objection either."; "his yapping" / "his big mouth"). Suggest one wording per pair, e.g. "What a dramatic guy." / "Still, I have no objection either." / "aside from his big mouth". -- waived: the JP pairs differ too (…, 依存/異存, うるさい/うるせェ); both wordings read fine
- [x] s094-0020 - Hodoro's `ひひひひひ…` - "Hee hee hee hee hee..." sounds like giggling. The laugh table keeps "Hee hee" for ふふ, and ひひ isn't in it. Suggest "Hehehehehe..." for this sneer. -- waived: ひひ is not in the Laughs table (needs a user ruling, as Douma's s106-1070/1181)
- [x] 0111, 0729: Misato stays gentle. -- waived: not a finding (positive note)
- [x] 0261, 0271: kei, Huojin (matches s092 and the skill list). -- waived: not a finding (positive note)
- [x] 0334: Ryuu's intro, Kagetsu High, Taitou Ward. -- waived: not a finding (positive note)
- [x] 0569/0570: the grandpa prophecy ties back to 0224. -- waived: not a finding (positive note)
- [x] s096-0077: Kyouichi stays brash. -- waived: not a finding (positive note)
- [x] s096-0102: Hodoro. -- waived: not a finding (positive note)
- [x] **Voices:** Ryuu's Kansai voice ("Hey now", "ain't", spaced "Ha ha") holds all chapter. Moroha says "Kyouichi-senpai", Amano calls Kyouichi "Eri-chan", the hero's name order is right, and Komaki says "Amano-san". -- waived: not a finding (positive note)
- [x] **Reveals:** Ryuu's hidden aim stays hidden, and his sudden anger at Hodoro carries into s096. -- waived: not a finding (positive note)
- [x] **Emotion and comedy:** the possession panic, the tsukkomi gags ("--Head out WHERE!!") and the ending scream all land. -- waived: not a finding (positive note)

### s098-1
- [x] **s098-1266** - 美里 「杏子ちゃん―――！！」 (Misato startled when Anko walks up) - "Kyouko-chan--!!" is the only place in the chapter where Misato doesn't say "Anko-chan" (she does at 0092, 0156, 0207, 0255, 0266, 1224, 1259, 1277, 1305 and 1311). The Japanese really does write 杏子ちゃん here, so the line is faithful, but a player will read it as a slip. Amano's "Kyouko-chan" at 1342 is fine: an adult using her real name. - `Anko-chan--!!` -- waived: faithful, the JP has 杏子ちゃん here

### s098-2
- [x] s098-1759 (`>>*`, the only NDS-new line) - それに、あなたは (cut-off repeat of s098-1658, which the PS1 English renders "And why are you doing something like this...?") - "besides" makes Misato sound like she's piling on an argument, when she is starting to ask him something. The cut-off reads fine at the end of the script. - suggested EN: "And you..." -- fixed

### s100-s102
- [x] s100-0198 / s100-0278 (`>>*`): JP gist "with this technique that killed Kyouichi Houraiji, my Kikei!!". After "You get to die first." the EN line reads as a loose fragment and doesn't clearly say "die by". Suggested EN: `By the same move that killed Kyouichi Houraiji... my Kikei!!` -- fixed ("By the move that killed...", both)
- [x] s100-0261 (`>>*`) into s100-0262 (PS1): JP gist "the killing intent stored as kei in the twist of the hips is linked from the Junteishi Method into the Enten Gousoku Method". In EN, 0262's "links the Junteishi Method into..." has no object, so the killing intent seems to drop out of the chain. It still reads. Suggested EN for 0261: `Listen up, Yatsurugi. That Kikei technique of yours takes the killing intent stored as kei in the twist of your hips and`. 0262 then reads on as "links the Junteishi Method..." -- waived: still reads (reviewer); 0262 is a PS1 line
- [x] All 18 `>>*` lines use the glossary terms: Kikei, hakkei, kei, Kenbukan, the Master, Vice-Master, Kyokuchuu Hatto. -- waived: not a finding (positive note)
- [x] Voices hold where the new lines meet the PS1 lines: -- waived: not a finding (positive note)
- [x] Callbacks are kept: -- waived: not a finding (positive note)
- [x] Laughs follow the table (Misato うふふ = Hee hee, Yatsurugi ケケケ = Kekeke). -- waived: not a finding (positive note)
- [x] The Genma line in s102-0210 is in the Japanese, so it isn't an early reveal. -- waived: not a finding (positive note)
- [x] The repeated runs in s100 are alternative branches. -- waived: not a finding (positive note)

### s104
- [x] s104-1004 (`>>*`) - (narration) 「、あたし～、そろそろ行くわね～。」 - This is carried over from the last review. The tag is narration, but the words are Urami's, so the box may show her line with no name. The Japanese is a fragment with a stray comma, and the line duplicates 1002 (probably another branch). - keep `I'll~ be going now~` but check the name box in game. -- waived: JP narration tag on a stray branch copy, QA note only
- [x] s104-0963 / s104-1012 - 村雨 「くくくッ、どうした？」 - The laugh table in glossary.md (D36) says ククク = "Heh heh heh". The English uses two "heh"s for three く. 0965/0968 「くくッ」 = "Heh heh" is correct. - `Heh heh heh, what's wrong? Can't take your eyes off me?` -- fixed
- [x] s104-0983 (`>>*`) - 裏密 「それより…式神というのを知ってる？」 - This is carried over and optional. It opens with "By the way", the same as her earlier question at 0362. The line reads on and keeps her "~" voice. - optional: `More importantly, {pr07}, do you know what <Shikigami> are~?` -- fixed ("More importantly")

### s106-1
- [x] s106-0207 - 中央区―――浜離宮恩寵庭園 - the caption drops the ward, unlike 0089 "Chiyoda Ward -- Hibiya Park". 0988 and 1083 also say "Koutou" without "Ward", so the three captions use different formats - "Chuuou Ward -- Hama-rikyuu Gardens"; "Koutou Ward -- Tomioka Hachimangu" (if they fit the width). -- waived: D18, the Ward forms are 204 px (box 168)
- [x] s106-1055 - そして―――、 - there is a stray comma after the dash ("And--,") - "And-- {pn} {pm}...". -- waived: D33 (JP ―――、 = "--,")
- [x] s106-0953, 0958, 0966, 0974, 1063, 1175 - ―――。 - "--." puts a period after the dash. Everywhere else the dash ends the line on its own - "then I--", "Mikado--", "No--", "As you wish--", "Indeed--". -- waived: D33 (JP ―。 = "--.")
- [x] s106-1070, 1181 - ひひ - Douma's creepy old-man cackle is rendered "Hee hee", which reads giggly. The laugh table doesn't cover ひひ - "Heh heh" or "Hehehe" (needs a laugh-table ruling). -- waived: ひひ is not in the Laughs table (needs a user ruling)
- [x] s106-1263 - ねェ、{pr01}。 - "Right, {pr01}?" right after Komaki scolds the hero reads as Aoi siding with Komaki. The same line at 1258 is "Say... {pr01}." - "Say, {pr01}." -- fixed
- [x] 0100: Aoi's relative clause made into its own sentence still flows into 0101. -- waived: not a finding (positive note)
- [x] 0187: Murasame's voice holds and it leads into 0188. -- waived: not a finding (positive note)
- [x] 0793: "Lord Douman Ashiya" matches 0405 and 0825. -- waived: not a finding (positive note)
- [x] 1191: same wording as 1080. -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Murasame cocky and easy-going, Mikado haughty, Fuyou formal, Akizuki polite, Tomoaki campy, Kyouichi slangy. -- waived: not a finding (positive note)
- [x] Head counts agree: party of seven (1030, Mikado branch), six (1129, Murasame branch), eight with Mikado and Fuyou (1131). -- waived: not a finding (positive note)
- [x] Hints are kept as in the Japanese, nothing revealed early: -- waived: not a finding (positive note)

### s106-2
- [x] s106-1304 - 大切な人が志半ばで死に至るという、(the sentence goes on into 1305: 啓司が天に現れた) - This line is the same as s106-1242 in the other branch, which ends with "--". This one doesn't, so the long subject runs straight into "appeared in the heavens" in the next box and reads clumsily. The two branches should match. - "A few years ago, a revelation that someone... dear to me would die with their dreams unfulfilled--" -- fixed the other way: 1242 drops its "--" to match 1304 (the clause runs on into "appeared in the heavens.", fixed so in d38cd6b)
- [x] This part is a second branch of the Tomoaki's Shadow exit and Akizuki's backstory: s106-1270–1307 mirror s106-1208–1245 in part 1. Apart from 1304, the English is identical. -- waived: not a finding (positive note)
- [x] No `>>*` (NDS-only) lines here. Every line reuses the PS1 English. -- waived: not a finding (positive note)
- [x] Names match: Murasame calls him "Masaki", Mikado says "Akizuki-sama", and Tomoaki says "Shii-chan". -- waived: not a finding (positive note)
- [x] Terms follow the glossary: "queen" for オカマ, "Evil Star", "Onmyoudou", "Head of the East". -- waived: not a finding (positive note)
- [x] Voices hold: Tomoaki camp, Mikado formal, Murasame easy with the stressed "JOB", Kyouichi slangy, Misato gentle, Akizuki quiet and polite. -- waived: not a finding (positive note)
- [x] The part ends mid-backstory at 1307. The branch picks up again at s106-1246 in part 1, so nothing is cut. -- waived: not a finding (positive note)

### s108-s110
- [x] s110-0123 - 因果の輪の内 - Ryuuzan says 因果の輪 three times in this chapter. s108-0288 and s110-0042 give "wheel of karma", but this line gives "wheel of cause and effect", so the echo of his own phrase is lost. - "to me, it all seems bound within the wheel of karma." -- fixed
- [x] s110-0010, 0028, 0032, 0041, 0042, 0045, 0050, 0066, 0106 - ―――、 / ―――。 - Only in the s110 flashback, the dash is followed by a comma or period ("That brat--,", "Let's see--.", "--."). Everywhere else in the chapter the line just ends on "--". - Drop the trailing comma/period: "That brat--", "Let's see--", "And take this baby with me--". -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] s110-0711 - caption 新宿区―――中央公園 - Written "Shinjuku Ward--Central Park", but the other captions (s110-0280/0370/0466/0555) use "Shinjuku Ward -- City Hall". - "Shinjuku Ward -- Central Park". -- waived: D18, "Shinjuku Ward -- Central Park" is 180 px (box 168)
- [x] s110-0170, s110-0350 - Misato えェ… - Her agreeing "Yes..." comes out as the hesitant "Well...". In 0350 she is answering the hero during her romance scene, and "Well..." reads as reluctance. - "Yes..." in both. -- fixed
- [x] s110-0003 - 何故、…岩戸を閉じたのじゃ！！ - A shouted question ends in "!!". - "Why did you close the rock gate of Sanzan Kokuou?!" -- fixed ("?!")
- [x] **s110-0260** (Misato, "Ryuuzan-san"): polite, matches her voice, and leads into Daigo's thanks. -- waived: not a finding (positive note)
- [x] **s110-0363** (Daigo, "No... it's nothing."): he catches himself on the Komaki route, which works. -- waived: not a finding (positive note)
- [x] **s110-0524** (Kyouichi, qigong/hakkei): "hakkei" matches s100 and the encyclopedia, and the line runs straight into 0525. -- waived: not a finding (positive note)
- [x] The parting scenes with Murasame and Mikado (alternate branches) are consistent. -- waived: not a finding (positive note)
- [x] In the flashback, the hero's parents are revealed only in this script, so nothing comes too early. -- waived: not a finding (positive note)
- [x] The five confession routes (Misato, Komaki, Kyouichi, Daigo, Hirasaka/Doushin) each keep their character's voice. -- waived: not a finding (positive note)
- [x] The fake-names joke works in English: "Sakura" covers the cut-off "Sakurai", and "Magamigahara" is a running gag that ends on Komaki's "Nobody's actually named Magamigahara!!". -- waived: not a finding (positive note)

### s112-s114
- [x] s112-0090 / 0092 - 道心「るぽないたあ」 (he garbles ルポライター, the Japanese loanword for a reporter-writer) / 醍醐「ルポライターのことですか」 (Daigo corrects him) - "repo-writer" doesn't read as a garble in English. It looks like an odd but real word, so Daigo's "do you mean a reporter" lands weakly as a correction. The earlier text, "free-lunch reporter" corrected to "freelance reporter", made the joke land. - **"Yeah, said she was a 'free-lunch reporter' or some such..."** / **"By any chance, do you mean a freelance reporter, Sensei?"** -- waived: reworded in d38cd6b ("repo-writer" / "reporter"); the correction still reads
- [x] s112-0115 / 0487 / 0504 - ふふん - It is "Heh," at 0115 but "Heh heh." at 0487 and 0504, for the same smug snort from the same speaker. This word isn't in the laugh table. - Use one spelling, e.g. **"Heh."** in all three. -- fixed (0115 now "Heh heh" like 0487/0504)
- [x] The earlier review's two Minors are fixed: -- waived: not a finding (positive note)
- [x] The NDS-only line s112-0203 ("But in the end, over all those long ages,") reads on into the PS1 lines 0204–0205 in Doushin's gruff voice. -- waived: not a finding (positive note)
- [x] The voices hold all the way through: -- waived: not a finding (positive note)
- [x] These jokes keep their punchlines: -- waived: not a finding (positive note)
- [x] The reveals come where the script makes them: the Vessel of Kouryuu, Genma's son, the Vessels of Light and Shadow, Hakka and Fonglong, and Yagyuu's name. -- waived: not a finding (positive note)
- [x] The Sakuma block at 0024–0034 and the doubled Ryuu and Doushin versions of the Kidou explanation in s114 are branch content, so they aren't breaks. -- waived: not a finding (positive note)

### s116
- [x] **s116-0367** – 子どもの頃から…好きじゃなかったな – "I've never much liked Christmas" says she still doesn't, which clashes with 0379 ("These days, I think Christmas isn't so bad"). – "As a kid, I never much liked Christmas." -- fixed ("as a kid, I never much liked Christmas.")
- [x] **s116-0330** – {pr26}――― – stray period in "{pr26}--." – "{pr26}--" -- waived: D33 (JP ―。 = "--.")
- [x] **s116-0794** – ウチは女子校だから – "It's a girls' school" has no clear "it". – "Mine's a girls' school, so anyone without a boyfriend has to go." -- fixed
- [x] **s116-0887 / 0904** – エヘッ / ヘヘッ – Marie gets "Hehe", but Takamizawa's えへッ is "Ehe". The laugh table doesn't cover えへッ. – Marie 0887: "Ehe, sorry I'm late!!" -- fixed (Marie's エヘッ = "Ehe" like Takamizawa's えへッ; ヘヘッ stays "Hehe")
- [x] **s116-1251** (`>>*`, narration) – ちょうどいいぜッ！！ – an unattributed lowercase echo of Delinquent C's 1249 line, between the two copies of Delinquent B's 1250/1252. The Japanese fragment is just as odd, so it's probably a display leftover. Check it in game. – "...just what I need!!" -- waived: stray JP fragment, same class as the garbled-lines item; the JP is just as odd
- [x] **Captions, inconsistent format**: -- waived: D18 (caption box 168 px; the Ward/station forms do not fit, tight "--" as s166-0121)

### s118-1
- [x] s118-1375 - あいつのいうことは、いまいち的を射《え》んな - In English, "never quite hits the mark" suggests Urami is wrong. Daigo means what she says doesn't make sense or wanders off the point, which is why Kyouichi follows with "normal folks can't understand her." - "She never quite gets to the point, does she." -- waived: ruled in line review (polish line 6: doubt, "doesn't quite hit the mark")
- [x] s118-0472, 0488, 0495, 0510, 0511, 0513, 0515, 0518, 1358, 1359, 1362 - Urami's うふふ…ふ～ laughs - The "Hee" count is one to three short of the ふ count, which breaks the Laughs table (one hee per ふ). The matching lines 0473, 0481, 1345, 1355 and 1371 count correctly. - Recount, e.g. 0488 うふふふふふ～ = "Hee hee hee hee hee~". -- fixed (Urami recounted game-wide)
- [x] s118-0944 - 天野 ふふふ… - Rendered "Hee hee hee...", but the next line, 0945, renders the same ふふふ as "Hee hee". The table's "everyone else" row (Amano's own row covers only katakana フフフ) gives "Hee hee". - "Hee hee..." -- fixed
- [x] s118-0233, 0656, 0679, 0739, 0759, 0816, 0834, 1137 - {prNN}―――(―――)。 - These have a stray period after the dash ("{pr16}------."); the other confession endings drop it. - "{pr16}------" -- waived: D33 (JP ―。 = "--.")

### s118-2
- [x] **s118-1656, s118-1657** (`>>*` narration) - JP is leftover fragments: `ぞ、{pr02}！！` (the tail of Daigo's line at 1655) and `挨拶にいかんとなァ。` (the tail of 1576), with no speaker. They sit between the battle start (1655) and the repeated block (1658+). The EN copies the fragments ("go, {pr02}!!" / "have to go pay my respects."). If the game ever shows them, a player sees orphan text. Please check they are dead data (warp to s118 near 1655). If they are, no change is needed. If they show, leave them as they are, because the Japanese is the same. -- waived: stray fragments, same class as the garbled-lines item (polish line 18); the JP is the same
- [x] **s118-1467** Maria - `そうね…。` is hesitant agreement with Inugami's "Isn't that right, Sensei?". "Let me think..." makes her sound like she is thinking it over, not reluctantly agreeing. Suggest: "Well... I suppose so." -- fixed ("I suppose so...")
- [x] **s118-1637 / 1718** Rikudou - `フフフ` → "Hmhmhm". That spelling isn't in the laugh table, where "others" get "Hee hee" for フフフ. Her menacing persona arguably fits "Heh heh heh", which matches her ククク. Suggest "Heh heh heh." and adding a Rikudou row to the table. -- waived: D36, characters other than Maria keep their own laugh, one spelling each (Rikudou's 2 フフフ lines both "Hmhmhm")
- [x] **s118-1603 / 1684** Daigo - `――――――` → "------". The style rule is `―――` → "--", so a doubled dash would be "----". This is a PS1 line, so it's cosmetic only. -- waived: D33 (dash runs keep the JP length, ―――――― = "------")
- [x] **Seams:** the only `>>*` dialogue lines are 1587 and 1668 ("and it's getting darker and darker!!"). Both carry on cleanly from 1586/1667 in Komaki's voice. -- waived: not a finding (positive note)
- [x] **Voices:** Maria's "Fufufu", Misato's "Hee hee", Komaki's "Ehehe" and Inugami's dry tone all stay consistent. -- waived: not a finding (positive note)
- [x] **Spoilers:** Inugami's "distant relatives" cover story gives nothing away. Rikudou's second-personality lines (1648–1650) match the Japanese, so no early reveal. -- waived: not a finding (positive note)
- [x] **Duplicate block:** 1658–1731 repeats 1577–1650 word for word, presumably a second route. Not flagged. -- waived: not a finding (positive note)

### s120
- [x] s120-0602 - だからかも…看護師さんに憧れるのは - "Maybe that's why. Why I long to be a nurse--" is a bit stiff, and the next line, 0603, says "become a nurse" again right after it. - "Maybe that's why... why I dream of being a nurse--" -- fixed
- [x] s120-0190 / s120-0226 - Kyouko's 待ちなさいよ, Sakuma's ネーちゃん line - Both read fine and match the s154 replay of this scene. They are worded slightly differently from the s002 prologue they replay ("H-Hey, hold it right there, you two!" / "the nurse nee-chans at the hospital."). Not a break; at most, align them in the polish pass. - optional: "H-Hey, hold it right there, you two!" -- waived: optional; both read fine and match the s154 replay

### s122-1
- [x] **s122-0740** – JP うふッ (Takamizawa, "then it's settled") – the line uses "Hehe", which isn't in the laugh table. Her other laughs follow the table (0696 えへッ = "Ehe"). – suggested EN: `Hee hee, then it's settled~!!` -- fixed ("Hee hee": うふッ = house "Hee hee")
- [x] **s122-1269 vs s122-1274/1303** – JP 院長先生 / 岩山先生 – Sayo says "the Director" and then "Iwayama-sensei" a few lines later. Some players may not see that both mean the same person. Optional. – suggested EN: `I was with Iwayama-sensei until just now,` -- waived: glossary: 院長先生 = "the Director"; faithful to the JP

### s122-2
- [x] s122-1380: `ねェ、{pr03}。` is Komaki getting the hero's attention before she asks a question. "Right, {pr03}?" reads as if she wants agreement, so it doesn't lead into the next line, "Do you have... any idea?" Suggested EN: `Hey, {pr03}.` -- fixed

### s124-s136
- [x] s134-0666 - (narration) `顔も / ` - This is a fragment the NDS port added, and the English "Even the face" is a fragment too, at the end of the script. If it shows in game it means nothing. Check in game whether it displays or is a leftover string. If it is dead, leave it; if it displays, find where the line goes on. -- waived: stray NDS fragment at the script end, same class as the garbled-lines item
- [x] s134-0012 - 鬼勁…だと…？ - "Kikei... you say...?" is stiff and archaic for Kyouichi, who has just been hit. Suggest: "Kikei...?" or "Kikei? The hell's that...?" -- fixed ("Kikei... did you say...?")
- [x] s134-0205 / s134-0257 - 柄の悪い男: 兄貴ッ！！ - The same thug calls the same man "B-Big Bro!!" and later "B-Boss!!". Pick one: "B-Boss!!" in both. -- fixed (both "B-Boss!!")
- [x] s134-0560 - ふ～ん。何だそりゃ？ - Kyouichi's "What's that supposed to mean?" comes three lines after his "What's that supposed to be?" (0557), so it reads like a repeat. Suggest: "Huh. So what's it mean?" -- fixed ("Hmm. So what's that mean?")
- [x] s134-0235 - こんな頭悪そうな奴が、俺の子ども《ガキ》な訳ねェだろッ - "a dumb-looking kid like this could be my brat" says kid and brat in one line. Suggest: "As if a dumb-looking punk like this could be my kid!" -- fixed
- [x] s134-0113 - 痛い目みたくなかったら… - "If you don't want to get hurt, you'd better leave it at that." is a little flat for Kyouichi. Suggest: "If you don't wanna get hurt, I'd quit while you're ahead." -- waived: taste; reads fine
- [x] **s124-0248:** Daigo's line matches the matching lines for Kyouichi, Misato and Komaki. -- waived: not a finding (positive note)
- [x] **s126-0044:** Ryuuzan to Genma; the hero's parentage is already revealed by this final chapter. -- waived: not a finding (positive note)
- [x] **s126-0090/0091 and 0109/0110:** Yagyuu's Edo birth and 300 years, and Daigo's "mere 300 years", agree with each other and lead straight into "MERE... you say?". -- waived: not a finding (positive note)
- [x] **s128 Vessel of Shadow flashback (Shirou, Jill, "HE"):** calls back Maria's "Vessel of light / Vessel of shadow" (s124-0007) and reads on into Yagyuu's dying line. -- waived: not a finding (positive note)
- [x] **s132 epilogue (0010–0014):** leads cleanly into Daigo's PS1 line "As long as human desire never runs out". -- waived: not a finding (positive note)
- [x] **s134 nurse joke (0251/0258):** the setup and the "nurse nee-chans" punchline both land, and follow the nee-chan ruling. -- waived: not a finding (positive note)

### s138-s142
- [x] **s138-0234** - か・っ・こ・付・き・の《転校生》 - still "BRACKETS and all" in caps, which reads oddly (earlier minor, not fixed). - `Either way, he's a <Transfer Student>, brackets and all...` -- waived: D33 keeps caps for the emphasis dots
- [x] **s140 dash punctuation** - lines still end "--." or "------," (0036, 0043, 0044, 0078, 0088, 0089, 0109). 0043/0044 "You too------, / and me too------." is clunky (earlier minor, not fixed). - `You too------` / `and me too------`, and drop the period after "--" in the others. -- waived: D33 (JP ―。/―、 = "--." / "--,", dash runs keep the JP length)
- [x] **s142-0129** - narration 「壬生」 - still "(untranslated)". Probably a stray tail record; check that it never shows on screen (earlier minor, not fixed). -- waived: stray tail record, tracked by the garbled-lines item (polish line 18)
- [x] **s138-0776 / 0786 tense** - the new narration mixes past and present ("appeared" next to "watches"). The PS1 lines around it mix tenses too (earlier minor, not fixed). -- waived: tense follows the PS1 narration (waived before)
- [x] **s138-0754** - 犬神さ…ん…？ - "Inugami... -san...?" is an awkward split. - `Inugami-sa... n...?` -- fixed
- [x] **Laughs:** -- fixed (Inugami's ははははッ "Hahahaha" in both, s138-0038); s138-0118 Kyouko's hiragana へへへ keeps the house "Heh heh"; Komaki's へへへ "Heh heh" and Kyouichi's "Heh heh heh" are each one spelling per character

### s144-1
- [x] **s144-1344/1345/1346** (`>>*` 1345) - これからも、あたしの…たくさんの子ども達に夢を与えるような、そんなヒーローでいてね - "be my... / a hero who gives dreams... / stay just like that, okay...?" No longer says "be" twice, but "stay just like that" doesn't clearly point back to "a hero". Suggested 1346: "that's the kind of hero I want you to stay, okay...?" -- fixed (reviewer's wording; d38cd6b's fix kept "be" from repeating)
- [x] **s144-1104** - うふふふふふふふふ～ (8 ふ) - "Hee hee hee hee hee hee~" has only 6 hees. Urami's laugh rule is one "hee" per ふ, and 1066, 1072 and 1106 follow it. Suggested: 8 hees. -- fixed (Urami recounted game-wide)
- [x] **s144-0417** - その名も、コスモファイターＢ… - "His name: ... his stage" talks about himself in the third person. Fine if read as an announcer voice. Suggested: "The name: Cosmo Fighter Black. The stage: the world--" -- waived: taste; reads as his announcer voice
- [x] **Punctuation:** -- waived: D33 ("--." for ―。), D18 captions; spacing after "--" follows each PS1 line (taste)

### s144-2
- [x] s144-1532 - JP …{pm}…君。 - The bare "-kun" after the ellipsis ("...{pm}...-kun.") looks like a stray fragment. - `...{pm}...kun.` or `...{pm}-kun...` -- fixed
- [x] 1523 double period: fixed. -- waived: not a finding (positive note)
- [x] 1583: now "Hee hee hee... Of course." -- waived: not a finding (positive note)
- [x] 1604 stray space: fixed. -- waived: not a finding (positive note)
- [x] 1607, 1615 and 1697: now "Fufufu", which follows the D25 laugh ruling for Maria. -- waived: not a finding (positive note)
- [x] 1438 "HEART" and 1569 "THOUGHT": capitals for emphasis dots are used the same way in both places, so no change needed. -- waived: not a finding (positive note)
- [x] This part has no `>>*` lines. It is all PS1 English. -- waived: not a finding (positive note)
- [x] Voices stay consistent: -- waived: not a finding (positive note)
- [x] Branch replies were not counted as breaks. -- waived: not a finding (positive note)
- [x] The file ends at 1738, mid-montage, the same as before. -- waived: not a finding (positive note)

### s146-s148
- [x] **s146-0274, s146-0279** – Narutaki (tagged 男) ははは – written "Ha ha ha" with spaces, but s146-0337 and s148-0078 have "Hahaha", and the glossary puts Narutaki in the joined row – change to "Hahaha." -- fixed
- [x] **s146-0932 onward** – Narutaki's register shifts. At the park he uses contractions ("I've been looking for you", "I'll be staying there"); from the dojo on he drops them entirely ("I will likely be up all night", "It is late"). The Japanese register doesn't change – pick one: light contractions throughout, or keep the formal tone deliberate for the serious scenes. -- waived: taste; the formal tone suits the serious dojo scenes
- [x] **s146-0471–0473** – narration "基本的に攻略本に記している分岐条件で調べます…" is a developer or strategy-guide note and is still Japanese – confirm the game never shows it. If it can show, blank it or translate it. -- waived: developer note with no English, stray data like the garbled-lines item; needs the in-game check
- [x] **s146-1072, 1076, 1085, 1086, 1089** – a dash runs into punctuation ("Let's see--.", "with me--.", "this kid--,", "--,", "Even so--,"). Every other line ends on a bare "--" – drop the trailing "." / ",". -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] **s146-0654** – Sanokusa あーはははははッ – "Ah ha ha ha ha ha!!" goes against the glossary's joined あはは – "Ahahahahaha!!" -- fixed (also s150-0173/0182)
- [x] **s148-0115** – 君の力《・》を – the emphasis dots are dropped, and lowercase "power" blurs into <Power> – "Show me your STRENGTH." -- fixed ("Show me your POWER.": caps for the emphasis dots, D33)
- [x] **s148-0045** – 友のために闘え – "Fight for friends..." reads flat – "Fight for your friends..." -- fixed
- [x] **s146-1283** – Higa says "{pm}-kun". Everywhere else he uses the bare surname, but the Japanese has くん here – keep it to match the Japanese. Note only. -- waived: JP has くん; kept faithful

### s150-s152
- [x] **s152-0127/0128** (`>>*`) -- fixed
- [x] **s152-0135** (`>>*`) -- fixed ("I feel the same... about you")
- [x] **s150-0156** (PS1 line) -- fixed
- [x] **s150-0173 / s150-0182** (PS1 lines) -- fixed
- [x] **s152-0215–0217** (PS1 lines) -- fixed
- [x] **New NDS lines:** all 24 `>>*` lines read on from the PS1 lines around them, with no seam breaks. -- waived: not a finding (positive note)
- [x] **Names:** used the same way as the Japanese. Higa and Satomi say {pm} / {pm}-kun; Narutaki and the father's voice say {pn}. -- waived: not a finding (positive note)
- [x] **Voices:** Narutaki is formal "-tamae" with the hero and casual "I/Let's" with Kamui. Higa stays casual and laughs with the spaced "Ha ha ha". Sanokusa's "Heh heh heh" follows the laugh table. -- waived: not a finding (positive note)
- [x] **Reveals and setups:** Genma is named as the hero's father and Kamui's hint about his pupil in Shinjuku stays vague, so neither gives anything away too early. Narutaki's "a heart that wishes to protect" from s150-0024 comes back in s152-0088, and Satomi's "you're a bad liar" farewell lands. -- waived: not a finding (positive note)

### s154
- [x] s154-1463 - `､ぜ、{pr00}。` (a leftover tail of 行こうぜ in the data; it sits between two "That just leaves the 3rd floor / Let's go" pairs) - the English "go, {pr00}." is a fragment and also carries the narration tag. If it can ever show on screen, it reads as broken text; it is probably dead data. - Check whether it can be reached. If it can, use "Let's go, {pr00}." under Kyouichi's tag; if not, leave it. -- waived: stray tail, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s154-0408 / s154-1086 / s154-1432 - Kyouko's ふふふふッ - "Hee hee hee hee" breaks the laugh table, which caps 4+ ふ at "Hee hee hee". - "Hee hee hee." -- fixed
- [x] s154-0003 - Student A's くくくッ - "Heh heh." is one laugh short of the table (ククク = "Heh heh heh"). - "Heh heh heh. We'll teach you who you're messing with..." -- fixed
- [x] s154-0006 - Student C's けけけけッ (a thug laugh) - "Keh heh heh heh!" doesn't follow the table's thug ケケ/ケケケ = "Keke/Kekeke" spelling. - "Kekekeke!" -- fixed
- [x] 0056 (girl: "no fair, I was gonna ask that too"), 0751 (Kyouko: "Hey, wait! ... hold it right there!") and 0445 (Kyouichi: "If you're a man, quit flinching!") all read on from their neighbours, in voice. -- waived: not a finding (positive note)
- [x] 0871/0877/1256/1263 ("Fortune-telling is for women and kids") fit Kyouichi's dismissive tone. Each reads on from the "Yeah, yeah" before it and into "Well, let's go" after. -- waived: not a finding (positive note)
- [x] 0787 (Sakuma: the nurse nee-chans' "service") follows the ruling. It runs on from 0786 "Then you'd better enjoy..." into 0788 "If you're still in the mood by then...", so the threat still lands. -- waived: not a finding (positive note)
- [x] Kyouko is in 3-B next door; Urami is in class B. -- waived: not a finding (positive note)
- [x] Inugami's interest in the hero's name, and the Inugami–Maria argument, stay vague and give away no late reveal. -- waived: not a finding (positive note)
- [x] The recurring gags keep their punchlines: Kyouichi's fake-polite getaway, the "Anko" yelp, the price list, Urami's "~" speech. -- waived: not a finding (positive note)

### s156-s164
- [x] s160-0196/0197 – JP 「お前も、さらりとキツイ事をいうねェ」 / 「まッ、マサキが無事だったんなら…」 – Both lines are Murasame's, replying to Mikado's "bourgeois sentiment" speech; next come 0198 Mikado "……" and 0199 Murasame "What?". But both carry the 御門 tag, so if a name plate shows, Mikado appears to tease himself. The Japanese has the same tag (native bug), so per the ruling the tag stays. If the build can override a speaker, tag these Murasame; otherwise leave them. -- waived: speaker tags follow the Japanese (native tag)
- [x] s160-0778 (`>>*`, narration) – 「井・コスモレッド）」 – Stray fragment of a credit line, translated as "Cosmo Red)". Harmless if unreachable. Check it never shows; if it can, use "(Akai: Cosmo Red)" or blank it. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s162-0183 (narration) – 「れは、嬉しゅう御座います。」 – Stray tail of 0182, and its EN is the literal placeholder "(untranslated)". Check it never shows; if it can, give it 0182's text: "...That would make me very happy." -- waived: stray tail, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s156-0099/0100 – 「…こう呼ばれている…」「魔人学園―――とな。」 – The title drop goes slack: "came to be called... / Majin Academy, they say." says the same thing twice. Suggested EN: "Majin Academy--the Demon Academy." or just "Majin Academy." (PS1 line, polish only.) -- waived: user ruling D36 (s004-0100 keeps "they say"; same title drop)
- [x] s162-0164/0165 – 「タルトを焼いて、テーブルに花を飾って、」「一緒に、お茶を飲もう？」 – Sentence runs across the box but restarts with a capital: "...on the table, / Together... won't you have tea with me?" Suggested EN: "together... won't you have tea with me?" -- fixed

### s166-s168
- [x] s166-0041 / s166-0121 / s166-0926 - captions 北区―――如月家 / 骨董品店内 / 公園 - Still unfixed from the last review. The three captions are formatted differently: "Kita -- Kisaragi Residence", "Kita Ward--Kisaragi Antiques" and "Kita Ward -- Park". - 0041 "Kita Ward -- Kisaragi Residence"; 0121 "Kita Ward -- Kisaragi Antiques" -- waived: D18 (ruled, polish line 47: s166-0041 tight 180 px; spaced forms 180-192 px, box 168)
- [x] s168-0081 - caption 北区王蘭高校―――三年四組 - Still unfixed from the last review. It drops the ward, unlike the other captions. - "Kita Ward, Ouran High -- Class 3-4" -- waived: D18, "Kita Ward, Ouran High -- Class 3-4" is 204 px (box 168)
- [x] 0652 now reads "As if I could tell her...". -- waived: not a finding (positive note)
- [x] 0672 and 0885 now say "cowardly", so 0713 "coward... Just as you said" calls back to them. -- waived: not a finding (positive note)
- [x] 0087/0088 no longer have the double "since/so". -- waived: not a finding (positive note)
- [x] 1014 now matches 0967. -- waived: not a finding (positive note)
- [x] "Iceman" at 0093 is matched by "Cold-Blooded Woman" at 0452. -- waived: not a finding (positive note)
- [x] "cowardly" (0672) leads to "coward" (0713/0894/0948). -- waived: not a finding (positive note)
- [x] The favor (0284 → s168-0073 → s168-0113) pays off. -- waived: not a finding (positive note)
- [x] The school promise (s168-0077 → 0107) and the rain (s168-0108) are kept. -- waived: not a finding (positive note)

### s170-s172
- [x] s170-0745 (`>>*`, narration) - 「でも / 思ってるのか？」, a leftover fragment of 0740 - It still reads "...you think?" and makes no sense if it ever shows on screen. 0746-0749 repeat 0741-0744. - "...you think you can win?" (or leave it if the line can't be reached). -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s172-0125 (`>>*`, narration) - 「―。」, a stray dash between two copies of 「いつか、一緒に―――。」 - It reads "--" and would show as an empty beat if reached. Same kind of leftover as 0745. - Leave it if the line can't be reached. Otherwise match it to the line next to it: "Someday, together--". -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)

### s174-s178
- [x] `s174-0032` (Takamizawa, `>>*`) - だってェ～、霧島君に会ったのってェ - She says "I" here, but she calls herself "Maiko" everywhere else, including the next line. Joined with 0033, "I haven't seen you… it's been sooo long" also says the same thing twice. Suggested: **"But~, Kirishima-kun~,"** so it runs into 0033's "it's been sooo long~, so Maiko's just sooo happy~!" -- fixed
- [x] `s174-0062` (Kyouko, `>>*`) - ふッふッふッふ… - The laugh table gives 4+ ふ as "Hee hee hee", and Kyouko's ふふふふッ at 0079 in the same scene already reads "Hee hee hee...". Suggested: **"Hee hee hee..."** -- fixed
- [x] `s174-0065` (Kyouko) - へへへッ。こんちわッ - The table gives Kyouko's へへへ as "Hehehe", and the `>>*` line at 0156 uses "Hehehe". This line says "Heh heh". Suggested: **"Hehehe. Hiya!"** -- waived: hiragana へへへ = house "Heh heh"; 0156 is her katakana ヘヘヘ, which the table gives "Hehehe"
- [x] `s174-0297` (narration, `>>*`) - lone ｗ → "w". Still unchanged from the last review. Check in game whether a box with it actually shows. -- waived: stray glyph, tracked by the garbled-lines item (nothing draws, polish line 18)
- [x] Captions `s174-0001` and `s174-0701`: "Shinjuku Ward--Shinjuku-dori" and "Shinjuku Ward--Central Park" have no spaces around the dash. Every other caption uses " -- ". Suggested: **"Shinjuku Ward -- Shinjuku-dori"**, **"Shinjuku Ward -- Central Park"** (if width allows). -- waived: D18, the spaced forms are 180 px (box 168); tight "--" as s166-0121
- [x] **Fixed:** 0018 now "Yeah.", 0640 "Yeah.", 0541 "Not at all.", 0122 "declare it an official miracle", s178 Maria's laughs all "Fufufu", 0321 caption now has spaces. -- waived: not a finding (positive note)
- [x] **Changed, acceptable:** 0114 is now "SUPER first-rate". The capitals stand for the emphasis dots on 超, and it still reads as dry. -- waived: not a finding (positive note)
- [x] **Open:** 0297, above. -- waived: stray glyph, as above (tracked by the garbled-lines item, polish line 18)
- [x] **Setups and callbacks:** the fever runs through the chapter until Kirishima collapses; Sayaka's jealousy pays off at s176-0102; the promise to Kyouko pays off at s176-0240; the remedial-class gag carries to Daigo at 0498. -- waived: not a finding (positive note)
- [x] **Wordplay:** the band/bond/bomb joke still lands. -- waived: not a finding (positive note)
- [x] **Voices:** Kirishima stays eager and polite with "Kyouichi-senpai", Ryuu folksy with "-han", Alan in broken English, Shigure stiff, Inugami terse. -- waived: not a finding (positive note)
- [x] **Reveals:** Maria and Inugami's true nature come out in s178 only because the Japanese states them there. -- waived: not a finding (positive note)

### s180-s210
- [x] s210-0066 (>>*) - 僕も自分の力で自分の街を――― ("I want to protect my own town with my own strength too", cut off) - "I too, with my own strength, my own town-----" reads stilted, and Kirishima loses his eager voice. The next line also has to carry "and the things precious to me" - suggested EN: "I want to protect my own town with my own strength too-----" -- waived: reworded in d38cd6b ("I too"); the cut-off mirrors the JP and 0067 completes it ("protect" there)
- [x] s210-0068 (>>*) - ファンレターや、スタッフの方々から ("from fan letters and from the staff") - "In the fan letters I got, and from the staff, / I heard..." mixes "in" and "from" - suggested EN: "From the fan letters I got, and from the staff," -- fixed
- [x] s210-0005 (PS1, same as s120-0120) - Komaki's へへへッ - "Heh heh heh" sounds smug, like a villain, not bubbly Komaki. The laugh table has no row for へへへ. If the polish pass adds one, use "Hehehe" here and in s120-0120 together. -- fixed the other way: Komaki's hiragana へへへ = "Heh heh" (28 of 36 lines); the 7 "Heh heh heh" lines (s002-0141/0191/0210, s038-1158, s120-0120, s144-0880, s210-0005) now match
- [x] s210-0004 (PS1, same as s012-1014) - Misato's うふふふ (3 ふ) - "Hee hee hee", but the laugh table gives "Hee hee" for 3 ふ (4+ ふ = "Hee hee hee") - suggested EN: "Hee hee. Maybe that's why--" (change s012-1014 too) -- fixed (both)
- [x] s180-0010 (>>*) - Kurusu's ヘヘヘッ - "Heh heh" is one beat short of the kana. Kurusu's クックックッ elsewhere is "Heh heh heh". Optional: "Heh heh heh, wondering how I can still move?" -- fixed
- [x] s180-0189 (PS1) - Inugami's じゃあな――― - "Later--." has a stray period after the dash - suggested EN: "Later--" -- waived: D33 (JP ―――。 = "--.")
- [x] s206-0118, s208-0090 - the JP is junk bytes (ｬ蒔・驚・制冬）両方 / 違い), probably quiz-answer data, not a story line, shown as "(untranslated)". Not a story problem; just confirm in game that nothing shows there. -- waived: junk JP, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s180 (Kurusu, Maria, Inugami, Iwayama): the >>* lines 0059, 0140, 0143 and 0162 read on into the PS1 lines around them. Kurusu's grief over his wife, Maria's death wish and Iwayama's "healing hearts" beat all keep their weight. -- waived: not a finding (positive note)
- [x] The voice in the shrine trials (s182–s202) stays formal and archaic throughout. -- waived: not a finding (positive note)
- [x] In the s204–s208 quizzes, Komaki keeps "Anko", "that idiot Kyouichi", "Takako-sensei" and "Inugami-sensei", which matches Kyouko's own "Everybody calls me Anko" in s210. The >>* lines (s204-0023/0032, s206-0004/0005, s208-0037/0073/0076) all match the quiz answers, and the s208-0037 count of six is right. -- waived: not a finding (positive note)
- [x] s210 introduction clips: Takamizawa's "~", Ryuu's "ain't", Mikado's haughty tone, Hinano's "Komaki-sama", Marie's simple speech and Alan's broken English all match the style reference. -- waived: not a finding (positive note)
