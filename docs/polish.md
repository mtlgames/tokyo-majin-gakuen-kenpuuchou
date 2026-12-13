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
- [x] **s002-1467 (`>>*`, the only line written for the NDS port):** JP is `けだな。`, a stray tail of `あとは、３階だけだな`, tagged as narration. The EN "...the 3rd floor." guesses which floor; the JP fragment names none. It sits between two copies of Kyouichi's "Let's go, {pr00}." If a player can reach it, it shows up as an odd narration box repeating 1465. Check whether it can be reached. If it can, use the neutral "...that's it." or leave it blank like the JP fragment. If it can't, it doesn't matter. -- waived: stray fragment, tracked by the garbled-lines item (in-game check pending)
- [x] **s002-0438 vs s002-0503 / 0847 / 1232:** 生物室 is "biology lab" in 0438 and "bio lab" elsewhere. Both read fine. Pick one if the polish pass wants them consistent. -- fixed: bio lab

### s004-s010
- [x] **s008-0464** – 美里 「ふふふッ。わたし…気を失ってたのね」 – D36 says hiragana ふふふ is the house "Hee hee", one spelling per character. Misato's other ふふふッ in this chapter, s010-0069, is "Hee hee", so "Fufu" here gives her two spellings. The count is also off, and "Fufu" reads like Maria's ruled laugh. – "Hee hee. I... must have fainted." -- fixed
- [x] **s006-0196** – 京一 「格闘技オタクの部長」 – this calls back the jab in s004-0033 (格闘技オタク = "Martial arts nerd"), but here it's worded "fight-nerd captain", so the repeat doesn't land as a callback. – "Or did the martial-arts-nerd captain finally snap some member's neck," -- fixed
- [x] **s008-0449** – 美里 「{pm}…くん…？」 – "{pm}... -kun...?" has a stray space and a dangling hyphen after the ellipsis, which reads oddly in a faint, half-conscious line. – "{pm}...-kun...?" -- fixed
- [x] **s008-0339** – 杏子 「さっすが、やっぱり頼りになるわッ」 – "That's my guys!" is a slightly awkward fixed phrase for さっすが. – "Knew it! I knew I could count on you!" -- waived: taste; さっすが reads fine as is
- [x] **The one NDS-only line, s008-0574** – it's a duplicate branch of Maria's s008-0572, and "...let's do our best this year." follows on naturally from the PS1 line next to it. -- waived: stray fragment, tracked by the garbled-lines item
- [x] **Voices** -- waived: not a finding
- [x] **Jokes** – these all land: -- waived: not a finding
- [x] **Hints that set up later reveals** – Inugami's "Don't. Trust. Her." and Maria's "a TRANSFER student" stress keep their weight without giving the reveal away. -- waived: not a finding

### s012-1
- [x] s012-0050/0225/1206 vs 1289/1312/1358 - 醍醐 はははッ - Daigo's laugh is spelled two ways in one chapter: "Hahaha!" and "Ha ha ha!". D36 says one spelling per character. - Use "Hahaha!" throughout (also matches Inugami 0635 and Kyouichi 1405). -- fixed: "Hahaha" game-wide for Daigo's はははッ (D36; also Inugami, Kurenai, Narutaki, Kyouichi; Liu keeps "Ha ha ha", Higa too; Amano ふふッ "Fufu", Fujisaki "Hee hee", Komaki エヘヘ "Ehehe", Jill "Fufufu")
- [x] s012-0128/0133 - 小蒔 きょ～いち～… - "Kyou-ichi..." reads as a hyphenated name, not a drawn-out growl. 1384 (きょーいちー) already has "Kyouichiii...". - "Kyouichiii..." -- fixed
- [x] s012-0046 - 京一 よッ、御両人 - 御両人 teases Daigo and the hero as a couple. "Yo, you two" loses that, so Kyouichi's 0049 "Two guys looking all chummy, that's creepy!" has nothing to bounce off. - "Yo, lovebirds." -- fixed: Yo, lovebirds.
- [x] s012-0642 / 0672 / 1246 - EN has manual ` / ` row breaks. 0642 has 4 rows ("The other evening, / you lot went into / the Old School Building, / didn't you?"), which is over MAX_ROWS=2. Not a story issue. Flagged only so someone checks that the build doesn't show it as overflow or a literal "/". - Remove the manual breaks and let the build wrap. -- waived: D17 pages (4 rows = 2 pages); validate ok

### s012-2
- [x] s012-1595 - マリア: わかったわ、ＯＫよ。 (she agrees to come) - "All right, OK." reads as a stiff double yes and doesn't sound like Maria's warm voice. - "All right. It's OK with me." -- waived: JP is a double yes too; taste

### s014-s016
- [x] **s016-0459** - JP: {pr02}も{pr02}だぞ。まったく… ("you're just as bad, honestly...") - The English says the name twice: "{pr02}, you're no better. Honestly, {pr02}..." The second name doesn't read naturally, since the Japanese doubling is part of the idiom. Suggested: "{pr02}, you're no better. Honestly..." -- waived: name tokens must match the JP (as polish line 49)
- [x] **s014-0088 and s016-1153** (`>>*` narration) - JP is a garbled fragment in half-width kana (ｵゃ、ずらかるぜ / ｽし、みんなで行くとするか). These look like leftover tails of the lines just before them (Kyouichi's よっしゃ、ずらかるぜ, Daigo's …みんなで行くとするか). The English ("...let's scram." / "...so let's all go.") reads fine. But if a player can see it, it shows up as a speakerless narration box that repeats part of a line, and in s014 the whole Maria/Daigo/Kyouichi exchange plays twice. Likely dead data. Worth one in-game check that it never displays; if it does, blank it rather than translate it. -- waived: stray fragments, tracked by the garbled-lines item

### s018-s020
- [x] s018-0694 - …そうだな。 (said before さて、どうしたもンか) - "...Let's see." followed by "Now, what should I do..." hedges twice in a row; the parallel route (s018-0369-0372) has only "Heh" then "I see"/"Well now, what to do." - suggested EN: "...Hmm." -- waived: reads fine; branch alternatives, no real gain

### s022-1
- [x] s022-0661 / s022-0667 (`>>*`) - いまいち的を射んな (Daigo can't make sense of Kyouichi's warning) - Still reads "That doesn't quite hit the mark." This sounds like Daigo saying Kyouichi is wrong, when he means he can't follow him. It also reads oddly right after "Girls don't interest that thing." This was raised in the earlier review and is unchanged - `Hmm. I'm still not following you.` -- waived: ruled earlier (polish line 6: doubt, not confusion)
- [x] s022-1265 - 高見沢「なんですかァ？」 - "Whaaat?" sounds annoyed or whiny, but she is cheerfully answering Komaki - `Ye~s?` -- fixed: Ye~s?
- [x] 0643 now reads "The Director?" -- waived: not a finding (confirms earlier fix)
- [x] 0712 is "Wh-What a huge voice...", so the "huge" joke in 0713 lands. -- waived: not a finding (confirms earlier fix)
- [x] 1205/1206 no longer repeat "Director". -- waived: not a finding (confirms earlier fix)
- [x] 1305 is "I'm counting on you~!!" -- waived: not a finding (confirms earlier fix)
- [x] 1387 is "Uh-huh..." -- waived: not a finding (confirms earlier fix)
- [x] **NDS lines (`>>*`):** all 11 fit their PS1 neighbours. These are the crystal shattering (0593/0594), the "welcome to our store" callback (0691/0693), Kyouichi's reaction to the nurse (0703), the trainee nurse line leading into "half a nurse" (0719/0720), the "rubbed off on me" line and Komaki's echo of it (0912 → 0982), and the map line (1031). -- waived: not a finding
- [x] **Continuity:** the "peeking" callback (0536 → 0594) is kept. So is the "six victims" callback (0286 → 0579). Iwayama's "something normal people don't have" pays off at 1205. Daigo's fear of ghosts is set up at 1155 and pays off at 1216-1252. The Urami and Inugami branches stay consistent. Arisa, Reiji and Sayo are named only where the Japanese names them. The Inugami and Iwayama hints give nothing away early. -- waived: not a finding
- [x] **Voices:** match the style reference for Kyouichi, Daigo, Komaki, Misato, Kyouko, Inugami, Urami (~), Takamizawa (~), Iwayama, Arisa and Sayo. Laughs follow D36: Iwayama's ひひ is "Heh heh", Arisa's katakana フフフ is "Heh heh" and her うふふ is "Hee hee". -- waived: not a finding
- [x] **Emotion:** strong throughout. Komaki's fear and anger at 0950-0959, Kyouichi's "I'll never let it happen" (0398) and Iwayama's prognosis (0997-0998) all land. -- waived: not a finding

### s024-s026
- [x] s026-0071: JP うふふッ (Misato). EN has "Ufufu.", which is Maria's D25 spelling. Misato's うふふ is "Hee hee" in s002 (the approved prologue) and s012, but "Ufufu" in s008 and here. D36 wants one spelling per character. Suggested EN: "Hee hee." -- fixed: Hee hee (also s008-0087/0094/0111/0461/0464, s030-0019)
- [x] s026-0009 / s026-0022 / s026-0158: Daigo says はははッ each time. EN gives "Ha ha ha!" at 0009 and 0158 but "Hahaha!" at 0022. Pick one spelling. Suggested EN: "Hahaha!" in all three. -- fixed
- [x] s026-0753: caption JP 目黒区鎧扇寺学園―――正門. EN "Gaisenji -- Main Gate" drops "Academy", which the next line uses ("So this is Gaisenji Academy."). Suggested EN: "Gaisenji Academy -- Main Gate", if it fits. -- waived: D18 (caption over 14 cells; Academy drops)
- [x] s026-0279 (NDS line): JP さァ…, Kyouko playing coy. "Who knows..." reads like a denial, but her next line points straight at the trio. Suggested EN: "Hmm, I wonder..." -- fixed: Hmm, I wonder...
- [x] **Fujisaki's brother speech (s024-0063 to 0072):** keeps her voice and the "onee-chan" ruling. -- waived: not a finding
- [x] **Kyouichi's comeback (s026-0305) and his promise to Urami (s026-0733):** both lead naturally into the next line. -- waived: not a finding
- [x] **Shigure (s026-1015):** formal and in character. -- waived: not a finding

### s028-1
- [x] s028-1442 - Daigo, そうだな… (said while thinking what to do next) - Kyouichi has just asked "So... what are you gonna do now?", and "I suppose so..." doesn't answer that question. - "Let's see..." -- fixed
- [x] s028-0690, s028-0904 - Misato, えェ… (a quiet yes) - Both times someone tells her "Let's go, Misato" or gives her orders, and "Well..." makes her sound reluctant. - "Yes..." / "All right..." -- fixed: Yes...
- [x] The `>>*` NDS lines (0068, 0411, 0420, 0456, 0526, 0547, 0874/1051/1235, 0914, 1124, 1313, 1326, 1578) all fit their seams. They keep the voice and the names. -- waived: not a finding
- [x] "Welcome to our store~!" (0411) fits with Anko's "thank you for your patronage" later (0440), so the shop-clerk gag in her nurse disguise lands. -- waived: not a finding
- [x] "out of juvie" (0874 and its repeats) is backed by the encyclopedia entry: Magatsu was sent to 少年院 (juvenile reformatory). It matches the flashback and gives nothing away early. -- waived: not a finding
- [x] The terms match the glossary: Director, Genjou High, Kiryuu Junior High, Sumida Kagura High, Boss (タイショー). -- waived: not a finding
- [x] Daigo's dream at 0275–0287 (speakers 少年A/少年B) matches the full flashback at 1380–1390 word for word, so it pays off. -- waived: not a finding
- [x] The emotional beats come through at full strength: Daigo's guilt, Kyouichi's "YOU... / WE are gonna save Komaki", Magatsu's cruelty. Shigure stays stiff and honour-bound and keeps his "Wahahaha" all chapter. The "Commander" nickname gag lands. -- waived: not a finding

### s030-s036
- [x] s030-0019 - 美里 「うふふッ。」 - Misato's laugh is "Ufufu." here, but "Hee hee" everywhere else in this chapter (s032-0109, s032-0179, s034-0208). D36 says one laugh spelling per character, with hiragana うふふ/ふふふ as "Hee hee". The same drift is in s008 (0087, 0094, 0111, 0461) and s026-0071, which are outside this chapter and belong to the game-wide polish pass. - suggested EN: "Hee hee." -- fixed
- [x] s032-0001 - (caption) 桜塚高校―――放課後 - "Sakurazuka -- After School" drops 高校. This is the first time the player sees Sayo's school, and a bare place name doesn't say it's a school. The other captions name the place fully ("Magami Academy -- Main Gate"). - suggested EN: "Sakurazuka High -- After School" (if the width fits). -- waived: D18 (ruled, polish line 47: 192 px > 168 px box)
- [x] The NDS-port lines all read on and match the voices around them: -- waived: not a finding
- [x] Continuity holds: -- waived: not a finding
- [x] How characters address each other stays consistent: Kyouichi says "Sayo-chan", Komaki says "Hirasaka-san", and Shirou drops -kun once he turns on the hero (s034-0474). -- waived: not a finding
- [x] The comedy beats land: the "pretty boy" and "Sakurai-kun" joke, "height and you-know-what", and "do me a favor and die". Sayo's death scene keeps the weight of the Japanese. -- waived: not a finding

### s038-1
- [x] **s038-1083, 1087, 1090, 1094, 1101** – 天野 ふふッ – These are "Hee hee". The D36 ruling says Amano's ふふッ stays "Fufu", and s098-1335 uses "Fufu" for her. Her ふふふ lines (1105, 1113, 1125) are correctly "Hee hee". – Suggested EN: "Fufu, long time no see." / "Fufu... Thank you." / "Fufu..." / "Fufu. Thank you, Kyouichi-kun." (×2) -- fixed: Fufu for Amano's ふふッ (also s040-0189, s044-0635, s046-0023)
- [x] **s038-0323** – 美里 「えェ…。」 agrees with Daigo's "So the Tokugawa graves are here?" before "But much of the grounds were sold off..." – "Well..." sounds hesitant and doesn't confirm. This is the same problem as 1136, which is now fixed there. – Suggested EN: "Yes..." -- fixed
- [x] **s038-1218** – マリア 「そうね…。」 is a resigned reply that leads into "You wouldn't be interested in someone like me, would you". – "Let me think..." reads as weighing a question, not giving in. – Suggested EN: "I see..." -- fixed: "I see..." (as PS1)
- [x] **s038-0271 vs 1024/1026/1037/1046** – 小蒔 えへへ is "Ehehe." once and "Hehe" everywhere else. D36 asks for one spelling per character. – Suggested EN: "Hehe." at 0271, or "Ehehe" throughout. -- fixed: Komaki "Ehehe" in s038 (her usual spelling, ~110 lines)
- [x] **s038-1599** – 小蒔 「…なんてねッ」 – Still "kidding!" (unfixed from the earlier review). She does want to read the hero's copy, so "kidding" undercuts the line. – Suggested EN: "thinking I'll just read {pr03}'s copy, or something! Ehehe." -- waived: なんてね = "kidding"; the line is faithful
- [x] 0318 "Let's see--" -- waived: praise note, not a finding
- [x] 1536 "What's that supposed to mean?" -- waived: praise note, not a finding
- [x] 0850 "A swiiimsuit?!!" -- waived: praise note, not a finding
- [x] 0874 the meek ボク line -- waived: praise note, not a finding
- [x] 1136 "Yes..." -- waived: praise note, not a finding
- [x] Misato's laugh is "Hee hee" throughout. -- waived: praise note, not a finding
- [x] Maria's "Fufufu" is now right under D25 (Maria only). -- waived: praise note, not a finding
- [x] The Sayaka scene, 0849–0878: Kyouichi's sword swings lead into Sayaka scolding him, and his meek "I'll be good" reply works. -- waived: praise note, not a finding
- [x] Fujisaki at 0903. -- waived: praise note, not a finding
- [x] Mizuki: archaic, poetic "Fufufu". -- waived: praise note, not a finding
- [x] Kisaragi: curt, precise. -- waived: praise note, not a finding
- [x] Hinano: very polite "Nee-sama"; Yukino is blunt. -- waived: praise note, not a finding
- [x] Takamizawa keeps her "~". -- waived: praise note, not a finding
- [x] Urami keeps her drawn-out "~". -- waived: praise note, not a finding
- [x] Anko's haggling gag lands. -- waived: praise note, not a finding

### s038-2
- [x] s038-1842 / s038-1946 - 異常なほど生臭いな ("unnaturally fishy") - Daigo's "Way too much." is a slangy tag that sounds flat for him - "Yeah... it reeks of fish. Unnaturally so." -- fixed: "Unnaturally so." (both)
- [x] s038-1911 - 神の裁きが下る - Mizuki calls him "my god" and "our great god" in lower case (1872, 1880), but here it's "God's judgment" with a capital G, which reads as the Christian God - "And then, divine judgment will descend upon this world..." -- fixed: "divine judgment" (also s074 copies)
- [x] s038-1910 - あと少しで、異界への門が開く ("in a little while, the gate opens") - "opens soon" is awkward - "...the gate to the other world will soon open." -- fixed: "will soon open" (also s074 copies)
- [x] **Kyouko:** sassy and money-minded; her ふふッ is "Hee hee", the shared laugh spelling under D36. -- waived: praise note, not a finding
- [x] **Komaki:** "Mornin'!!", "C'mon". -- waived: praise note, not a finding
- [x] **Daigo:** firm, and his fear of ghosts carries the "Daigooo... behind youuu" / City Hall gag. -- waived: praise note, not a finding
- [x] **Kyouichi:** cocky, itching for a fight. -- waived: praise note, not a finding
- [x] **Sakuma:** crude and menacing. -- waived: praise note, not a finding
- [x] **Mizuki:** archaic and poetic; "Heh heh heh" every time he laughs. -- waived: praise note, not a finding

### s040-s042
- [x] s040-0220: 如月 tag on 天野's line (江戸を護ってきた忍びの家系**なの**). Kisaragi isn't in the scene yet, and Daigo answers her with ですね. The tag probably comes from the Japanese data, but in game the name shows "Kisaragi" in the middle of Amano's explanation. Check in game whether the original shows 如月 here. If it doesn't come from the original, tag it 天野. The EN text itself is fine. -- waived: speaker tag comes from the JP data (tags follow the Japanese)
- [x] s040-0189: 天野 ふふッ is "Hee hee". D36 says Amano's ふふッ stays "Fufu". Suggest "Fufu." -- fixed
- [x] s042-0027: 水岐 フフフッ is "Fufufu", a leftover from the D25 polish pass. D36 keeps D25 for Maria only, with one spelling per character. Mizuki's other フフフ in this chapter (s040-0004/0007/0022/0138, s042-0036) are all "Heh heh heh". Suggest "Heh heh heh..." -- fixed: Mizuki "Heh heh heh"
- [x] s040-0677 (>>*): ドイン（京一・怒・夏） is a stray dev label, rendered "Doin (Kyouichi, Anger, Summer)". It's already listed in docs/polish.md:18. Confirm the player never sees it. It sits between duplicate lines 0675/0676 = 0678/0679, which look like branches. -- waived: tracked by the garbled-lines item (in-game check pending)
- [x] >>* s040-0640 (Kisaragi: "I see. You are the shadows recorded in Tokugawa history--") follows 0639 cleanly, keeps Kisaragi's curt formal voice, and sets up Suikaku's "Accursed descendant of the Hisui" reply. -- waived: praise note, not a finding
- [x] The Deep Ones / "Shallow Ones" joke (s040-0576) works, because 0109 introduced "Deep Ones". -- waived: praise note, not a finding
- [x] The Hisui backstory is told twice, by Amano (s040-0219) and by Kisaragi (0426). Both read naturally, and Daigo's "anachronistic" line is repeated in both places, as in the Japanese. -- waived: praise note, not a finding
- [x] Suikaku's and Mizuki's archaic register holds, and so does the Baudelaire quote. Misato's grief beat (s042-0082 to 0088) and Daigo's restraint (s042-0059 to 0078) keep their strength. -- waived: praise note, not a finding
- [x] No reveal leaks early: Hirasaka is mentioned only as Aoi's lingering grief. -- waived: praise note, not a finding

### s044
- [x] **s044-0747** (PS1 line). JP: 上から二番目の弟 (the second-oldest of Komaki's younger brothers). **Problem:** "my second-oldest brother" can be read as an older brother. Line 0751 settles it, but only four lines later. **Suggested EN:** `Oh, that's the second-oldest of my little brothers.` -- fixed
- [x] **0932** (Kyouichi, "Who's sulking? I'm not some brat."): in voice, reads on from 0931. -- waived: praise note, not a finding
- [x] **1338 / 1408** ("HAAA--!!") and **1342 / 1412** ("<Power> of wind?"): fine. -- waived: praise note, not a finding
- [x] **1353**: an orphan fragment, probably never shown. Fine as it is. -- waived: tracked by the garbled-lines item
- [x] Alan calling Kyouichi "Kyochi", and the "Hooligan" pun. -- waived: praise note, not a finding
- [x] The "best fiends" / "best FRIENDS" joke. -- waived: praise note, not a finding
- [x] Kyouichi's beach fantasies. -- waived: praise note, not a finding

### s046-s048
- [x] s048-0110 / s048-0161 - 醍醐 はははッ - Daigo's laugh is spelled two ways in the same scene ("Ha ha ha!" / "Hahaha"). D36 says one spelling per character - use the same one in both, e.g. "Ha ha ha!" and "Ha ha ha, you said it." -- fixed: "Hahaha!" (as s048-0161)
- [x] s046-0099 - 葵を護ると、誓えマースか？ - "can you swear you protect Aoi?" reads as "swear that you're protecting her", not as a vow, and this line sets up Alan's "rivals" and "you disappoint me" replies. - "can you swear to protect Aoi?" (still off enough for Alan) -- fixed
- [x] s048-0001 - ウオオオオッ――― - "Uooooh--." has a stray period after the cut-off dash. - "Uooooh--!" -- waived: D33, JP ―――。 = "--." (3-dash run stays --)
- [x] s046-0353 (`>>*`, the chapter's only NDS-new line) - 尅I択 (garbled 選択) - "Choice" is fine as a choice-menu label. If it shows as a narration box between the two identical Komaki lines, the box would look odd, but the Japanese does the same. No change; just check it on screen once. -- waived: tracked by the garbled-lines item (in-game check pending)
- [x] The NDS-new line s046-0353 sits between Komaki's two identical "Which way should we try this time?" lines and reads fine. -- waived: praise note, not a finding
- [x] Voices hold all chapter: Kyouichi is slangy and teasing; Alan's broken English is steady ("Ellie", "Komaaki", "Kyochi/Kyouchi"); Fuukaku is archaic; Amano is crisp; Komaki is blunt. -- waived: praise note, not a finding
- [x] Running jokes land: -- waived: praise note, not a finding
- [x] Laughs follow D36: Amano ふふ = "Hee hee", Misato うふふ = "Hee hee". -- waived: praise note, not a finding
- [x] Continuity holds: "eight years" (s046-0322) leads into Amano's "Eight years ago?" and Alan's village in Mexico; the Aztec king fits Mexico; the Yougou Pine / Zenyouji history explains why the gate stays shut. -- waived: praise note, not a finding
- [x] Alan's revenge beat (s046-0326–0342) is as strong as the Japanese. -- waived: praise note, not a finding

### s050
- [x] s050-1179: JP is 幕末期に滅びたと聞いていたが。 ("I had heard they died out at the end of the shogunate, but..."). The English drops the "but" at the end, so the line doesn't lead into 1180-1181 ("...are surely not just borrowing the name"). Suggested EN: "I had heard they were wiped out at the end of the shogunate, after many battles with the Tokugawa, but..." -- fixed
- [x] s050-0713: JP is 雪乃ッ、箒。箒ッ: Komaki points out the broom Yukino is still holding, which shows she was listening in instead of sweeping. "Yukino, the broom. The broom!" is a little vague on its own. Suggested EN: "Yukino, you've still got the broom! The broom!" -- waived: literal JP, the gag reads from the scene
- [x] s050-1101: JP 霊的存在―――つまり、神の意志を聴き. "would hear spiritual beings--that is, the will of the gods" reads a little oddly. Suggested EN: "Himiko, a shrine maiden, would hear the spirit world--" -- waived: faithful split across 1101/1102; taste

### s052-s054
- [x] s054-0997 / s054-1002 - 俺の勘違いか… - Still "Am I wrong, then...", which reads stiffly before "I thought maybe you'd come after me." Not changed since the earlier review. - `Guess I got the wrong idea...` -- fixed: "Guess I got the wrong idea..." (also s038-1722)
- [x] s054-0586 / s054-0779 - caption 真神学園―――新聞部部室 - Still "Magami -- Newspaper Club", without "Academy", unlike "Magami Academy -- Rooftop". Fine if it's a width limit. - `Magami Academy -- Newspaper Club` -- waived: D18, caption box 168 px
- [x] s054-1313: now "What if our friends keep falling...", a fear rather than a fact. -- waived: confirms an earlier fix
- [x] s054-1388 (>>*): now "We'll hold this guy off." -- waived: confirms an earlier fix
- [x] s054-0966 / 0979: Maria's laugh is "Fufufu" in both, matching D25. -- waived: confirms D25
- [x] s054-1543 / 1604: now "This one comes with me to Lord Kozunu." -- waived: confirms an earlier fix
- [x] The s052 opening (Sakuma's death, Daigo running off) matches the flashback at s054-0420ff. -- waived: no finding (positive note)
- [x] Daigo asks what <Power> is for at 0009. The callback at 1331/1333 ("that's EXACTLY what he'd say") keeps the same wording. -- waived: no finding (positive note)
- [x] Clue chain holds: -- waived: no finding (positive note)
- [x] No early reveal: Gankaku won't name "a certain woman". That fits Amano's Bodhisattva Eye lecture without stating that it's Aoi. -- waived: no finding (positive note)
- [x] Both >>* seams read on: -- waived: no finding (positive note)
- [x] Voices hold all chapter: Kyouichi, Komaki, Misato, Kyouko (money gag at 0565-0579 lands), Urami's "~", Kisaragi, Amano, Ryuuzan, Inugami, Maria, Gankaku's pidgin and Enkaku's sneer. -- waived: no finding (positive note)
- [x] 1505-1510 (Kyouichi and Daigo at the Enkaku intro) is the same alternate or unused block noted last time. -- waived: unused block, no text change

### s056-s064
- [x] **s060-0513** - どう考えたって…ナチの鉤十字の方が有名 - Still unfixed from the earlier review. The line before ends "...but...", so the English reads "but... But really". - "Still, most people know it as the Nazi Hakenkreuz." -- fixed: PS1 "Really, though,"
- [x] **s060-0869 / 0934 / 0935, s062-0351** - 学院 - Jill calls the school "this institute"; everyone else, and the captions, say "Academy". It's consistent within his own lines, so it may be fine as his voice. - Use "academy" if one term is wanted everywhere. -- waived: 学院 is Jill's own word (not 学園)
- [x] **s060-0441** - The speaker tag is マリイ (big イ), a typo in the Japanese; everywhere else it is マリィ. Not a translation fault. Note for QA: check that the box shows "Marie". -- waived: JP tag typo, QA note only
- [x] **s062-0397** - Raikaku's line repeats in a second copy that the Japanese tags as (narration), so it shows with no speaker name. Carried over from the earlier review as a QA note. -- waived: JP narration tag, QA note only

### s066-s068
- [x] **s068-1157** (`>>*`): still open from the last review. The JP is mojibake `№墲ｹだな。` (it should be Inugami's 珍しい取り合わせだな) and the tag is still (narration). The EN "That's an unusual pair." is right. It sits in a repeated block (1157–1210 copies 1088–1141), so it's probably dead text. If it can play, the box has no Inugami name. Suggested fix: no EN change; tag it 犬神 if it turns out to be live. -- waived: garbled line, tracked by the garbled-lines item

### s070-s072
- [x] **s072-0086/0087** – JP: 少年たちは…鬼との戦いに終止符を打ち (the youths put an end to their battle with the oni) – the English says "fought the oni… brought that battle to an end", saying the fight twice in three clumsy verbs. Suggested EN, 0086: "the youths put an end to their battle with the oni spawned by the Kozunu family's grudge, which had endured since the Edo period," then 0087: "and defended this land of Tokyo to the last." -- fixed
- [x] **s070-0167** – JP: そんな態度しか取れないなんて (that's the only way you can act) – the "If…" sentence hangs, with no second half. Suggested EN: "Is that really the only way you can act...?" -- fixed
- [x] **s072-0108/0109** – JP: 静かに見守る…その後ろ姿を (watch quietly… their backs as they go) – "watch quietly... / over those young people" splits "watch over" across two boxes, and it reads awkwardly. Suggested EN, 0109: "those young people chosen by their era, as they walk on------" with 0108 as "For now, I'll simply watch over them quietly...". -- fixed

### s074-1
- [x] **s074-0970** (`>>*`, Daigo). JP 出所してきてたのか ("so he got out"). This replays the s028 Magatsu scene, where the same line is "So... he's out of juvie after all." three times (s028-0874/1051/1235). Saying "prison" here breaks the callback the player already saw. Suggested EN: "So... he's out of juvie after all." -- fixed
- [x] **s074-0850** (`>>*`, Hinano). JP それじゃあ、姉様 わたくしたちは、そろそろ ("well then, sister, we'd best be going"). "Should be going soon" softens the leave-taking a little. Suggested EN: "Well then, Nee-sama, we should be on our way." -- fixed
- [x] **s074-1048/1091/1127/1170 vs 1060/1082/1139/1161** (Mizuki flashbacks, PS1 lines). The same フフフッ is "Heh heh heh" in the first four lines and "Fufufu" in the second four. D36 wants one spelling per character, and the source chapters mix them too (s038, s042). Suggested EN: pick one spelling for Mizuki game-wide, e.g. "Fufufu" everywhere. -- fixed: Mizuki フフフ = "Heh heh heh" game-wide (D36; 8 lines in s038/s042/s074)
- [x] **Komaki's もう / まったく**. She says "Jeez" (0138, 0368) and "Geez" (0372, 0780, 0786, 0791, 1422), sometimes within a few lines of each other. Suggested EN: pick one spelling for her. -- waived: Jeez/Geez same word, mixed game-wide; taste

### s074-2
- [x] s074-1583 - `美里 ]月日が流れるのが、あっというまだったわ…。` (a leftover line with a broken `美里 ]` tag in the JP; same text as s074-1580) - EN "Misato ]The time went by in the blink of an eye..." is worded differently from the PS1 line s074-1580 "The months just flew by...". If this line ever shows in game, the same JP line would read two ways. It's already in status.md as translator UNSURE. - suggested EN: `Misato ]The months just flew by...` (or match whatever ruling the controller makes on the broken tag). -- waived: broken-tag line, tracked by the garbled-lines item
- [x] s074-1597 - あの子みたいなこと、いわないで (Fujisaki speaking of her dead little brother Kouji, named two lines earlier at s074-1586) - "that kid" sounds a bit distant for someone she loved. It's a PS1 line, so this is not a break, just tone. - suggested EN: `don't say things like he did......` -- waived: PS1 line, literal あの子 (3 copies)

### s076-s078
- [x] s076-0921 (`>>*`) - 日本最大の大天狗«おおてんぐ» - The furigana reads "ootengu", not "daitengu". "Greatest daitengu" also says "great" twice. - "This Tengu-sama is the mightiest great tengu in Japan, with immense power to ward off evil and bring good fortune." -- fixed
- [x] s076-0534 / s076-0542 (`>>*`) - 小窓があって… / この二つの窓のどっちか - Kyouichi first describes "a little window" that shows either bath. When he gets there it is "these two windows". The Japanese has the same wobble, but in English the number visibly changes. - 0534: "I scouted it out: there should be little windows there..." -- fixed
- [x] s076-0372 (`>>*`) - ほんなら、よろしゅう頼んます - "I'll be in your care" reads as a literal translation. The grandmother's other lines are folksy ("Thank you kindly", "Mind how you go, now"). - "Well then, I'll take you up on it." -- fixed
- [x] The other `>>*` lines (0126, 0376, 0381, 0385, 0404, 0662, 0704, s078-0054) read on smoothly from the lines before and after them, in the right voices. -- waived: no finding (positive note)
- [x] Urami keeps her "~" and "Hee hee". Maria uses Fufu/Fufufu, as ruled in D25. -- waived: no finding (positive note)
- [x] Inugami stays terse. -- waived: no finding (positive note)
- [x] The "loser" running gag keeps its punchline every time. -- waived: no finding (positive note)
- [x] s078-0054 picks up Tomoko's "something you'd protect" line from earlier. -- waived: no finding (positive note)
- [x] Sanat Kumara / Maou Daisoujou are both glossed as "Demon King Archbishop", which matches. -- waived: no finding (positive note)
- [x] No late reveals are given away. -- waived: no finding (positive note)

### s080-1
- [x] **s080-0634** - 京一 「やっぱり美里は目の付け所が違う」 ("Misato has better taste than *some* people") - "Misato really has an eye for the good stuff" drops the jab at Komaki, so her "What's that supposed to mean?!" (0635) has less to react to. - Suggested: "Nice! Trust Misato to pick something classier than food." -- fixed: "Misato's got better taste than some people."
- [x] **Chapter-wide** - Komaki's えへへ appears both ways: -- fixed: Komaki えへへ = "Ehehe" game-wide (D36; 32 lines)
- [x] **s080-1118 → 1120** - 醍醐 "Yeah, you're right." is followed two lines later by 小蒔 "Yeah... you're right!", which repeats it at the `>>*` seam (1119). - Suggested for 1120: "Yeah... okay!" -- fixed
- [x] **s080-1414** - 杏子 「敏腕ルポライター」 - "ace freelance reporter": "freelance" isn't in the Japanese, and Kyouko is in the school newspaper club. - Suggested: "ace reporter". -- fixed
- [x] 0469 matches the 500 yen in 0472. -- waived: no finding (positive note)
- [x] In 0760, 0768 and 0776 Komaki reads the fortune slips in her own voice. -- waived: no finding (positive note)
- [x] 0850 and 0853 read on into the lines around them. -- waived: no finding (positive note)
- [x] 1024 → 1025 reads on as one sentence. -- waived: no finding (positive note)
- [x] 1119 and 1284 read on. -- waived: no finding (positive note)
- [x] Urami keeps her "~", Hinano stays formal, the Rangers stay hammy and Marie keeps her simple speech. -- waived: no finding (positive note)
- [x] Kyouichi stays slangy, and his foreshadowing at 1149–1165 stays understated. -- waived: no finding (positive note)

### s080-2
- [x] **s080-1510** (`>>*`, narration) — JP: 戻ってきたみたいだしねッ ("looks like they've come back"), with no それに. -- waived: NDS-only fragment, tracked by the garbled-lines item

### s082-s084
- [x] **s082-0151** - 龍山邸―――竹林 - The caption "Ryuuzan's -- Bamboo Grove" reads cut off. Every other 龍山邸 caption says "Ryuuzan's House" (s050-0980, s054-1452, s108-0274/0337, s110-0051, s126-0038). - Suggested: "Ryuuzan's House -- Bamboo Grove" (if the width allows). -- waived: D18, "Ryuuzan's House -- Bamboo Grove" is 192 px (box 168)
- [x] **s084-0015** - いいか、てめェら - "Listen up, you guys" sounds soft for Kozunu. In s082 he says "Come now, humans" and "I shall devour". - Suggested: "Listen well, you lot. Don't you forget this." -- fixed: "Listen well, all of you" ("you lot" is Inugami's)
- [x] **s084-0016/0017** - なぜ俺がこうして再び《力》を得ることができたのかを - "Why it is that I, like this, was able to gain <Power> once again--" is stiff word for word. - Suggested: "how it is that I, like this, / came by <Power> once again--" -- fixed
- [x] **s082-0170** - そんなッ… (Komaki, shocked that Kozunu is back) - "But..." is weaker than her usual voice. - Suggested: "No way..." -- fixed
- [x] Kozunu's "precious things" (s084-0030) answers Misato's line in s082-0045/0093. -- waived: no finding (positive note)
- [x] "deep-rooted grudge" is used the same way in the thug's verse and in Kozunu's lines. -- waived: no finding (positive note)
- [x] Kyouichi's "None of this is over yet" (s084-0098) echoes Komaki's line in s082-0124. -- waived: no finding (positive note)

### s086-1
- [x] s086-1034 - 小蒔 「さッすが、センパイ！！」, teasing Kyouichi about Kirishima calling him senpai - "Just what you'd expect from a Senpai!!" is clunky; "a Senpai" reads oddly and the tease loses its snap - suggested EN: "Way to go, Senpai!!" -- fixed
- [x] s086-0981 / 1356 and s086-0984 / 0986 / 0992 / 1360 / 1381 - Tatewaki's laugh ケケッ / ケケケッ - the same laugh is spelled two ways in this chapter: "Keke" / "Kekeke" earlier, then "Kekeh" / "Kekekeh" on the rooftop - suggested EN: use "Keke" / "Kekeke" throughout (1356 "Keke, you guys really got no sense of timing."; 1360 "Kekeke, well, whaddya know..."; 1381 "Kekeke, by now Kirishima's probably already--"). -- fixed
- [x] s086-1363 - 帯脇 「霧島っちゃん」 - "li'l Kirishima-chan" here, but the same 霧島っちゃん is plain "Kirishima-chan" at 0954 / 0961 - suggested EN: "and like Kirishima-chan, y'know." -- fixed
- [x] **The one NDS-port line (s086-0101):** reads on from 0100 into 0102-0103 in Kyouichi's casual voice. -- waived: no finding (positive note)
- [x] **Callbacks:** -- waived: no finding (positive note)
- [x] **Address forms:** Kirishima calls Kyouichi Houraiji-san until 0746, then Kyouichi-senpai. Maria's laughs follow D25. Iwayama flirts in character ("Just my type"). -- waived: no finding (positive note)
- [x] **Jokes that land:** the idiom chain with Komaki's "BOTH happy occasions" retort, Kyouichi as Yellow because he looks like he loves curry, and "I wish I was that salt ramen". -- waived: no finding (positive note)

### s086-2
- [x] s086-1563 / s086-1644 - 少女 「きゃッ！！」 (a scream) - it reads "Ah!!", and the next line, あッ―――― (s086-1564 / s086-1645), reads "Ah------". So the scream and the gasp come out the same. Elsewhere in this part きゃ is "Kyah!!" (s086-1451) or "Eeek!!" (s086-1520). - suggested EN: "Kyah!!" -- fixed

### s088-s090
- [x] **s090-0074** - JP: 霧島《アイツ》が見たら、きっと喜ぶぜ (the ruby says "that guy", the kanji say Kirishima) - Problem: plain "That guy" comes right after Tatewaki's escape and the talk about him. In the branch that sends the group by Sakuragaoka (0071), a player could take "that guy" to mean Tatewaki. The ruby base tells us Kirishima is meant. - Suggested EN: "Kirishima'd be thrilled to see it, I bet." -- waived: ruby reading overrides the term (glossary; waived before, polish.md s090-0074)
- [x] **s088-0094** - JP: 初めから、そんなもんないだろッ (Komaki cuts Kyouichi down after he says there's "no room for me") - Problem: the joke still works but loses its bite. The ッ makes this a jab, and the EN reads as a flat statement. - Suggested EN: "Like there was ever any room for you!" -- fixed
- [x] s090-0115 is the only `>>*` line. Its JP is garbled in the source (黷驍ﾈよ…). The EN, "Don't you forget... this is only--the beginning.", matches Tatewaki's parting line at 0019/0113 and reads fine as the closing echo. -- waived: no finding (garbled JP, EN fine)
- [x] The rest holds together across the chapter: -- waived: no finding (positive note)
- [x] Voices hold: Kirishima's "-senpai", Tatewaki's crude talk turning archaic for Orochi, Daigo calm. Nothing gives a later reveal away: "that lying blowhard" names no one. -- waived: no finding (positive note)

### s092-1
- [x] **s092-0987 / 1286 / 1346**: these three captions start with 豊島区―――. 0001 renders that as "Toshima Ward --", but 0987 and 1286 still drop it and 1346 still says "Toshima --". Suggested EN: `Toshima Ward -- Ikebukuro East Exit` / `Toshima Ward -- Minami-Ikebukuro Park` / `Toshima Ward -- Abandoned House` -- waived: D18, every Ward form is over the 168 px caption box (180-216 px)
- [x] **s092-0299 / 0303**: Komaki's えへへ is still "Hehe..." in one line and "Ehehe." in the other, while 0598 also has "Ehehe." Suggested EN for 0299: `Ehehe...` -- fixed: Ehehe..., also identical JP in s094-0584/s144-0911
- [x] **s092-0886**: 霧島「そうですかッ！！」 is still "You do!!", which only works if the hero's choice wording fits it. 0881, the same JP, now reads "Really!? ...Thank goodness." Suggested EN: `Really!!`, or check the choice text. -- fixed: Really!! (as PS1 S17_1-0886)
- [x] **s092-1368**: 一体、どういうことなんだ？エリちゃん。 is rendered "What the hell's going on? Eri-chan.", and the name left after the question mark reads oddly. Suggested EN: `What the hell's going on, Eri-chan?` -- fixed
- [x] **s092-1338 / 1345 / 1367**: these lines end on a dash followed by a full stop ("true nature--.", "this way------.", "starved for blood------."). Other lines end on the dash alone. Suggested EN: drop the trailing `.` -- waived: D33, JP ―。 = "--."
- [x] 1328 now says "back at the cemetery". -- waived: not a finding (note)
- [x] 0630 now starts with a capital ("Let's hurry up and eat."). -- waived: not a finding (note)
- [x] 0193 now reads "you always get fans like this". -- waived: not a finding (note)
- [x] The four NDS-written lines (0020, 0095, 0159, 0164) read on cleanly from the PS1 lines around them. -- waived: not a finding (note)
- [x] The voices hold through the chapter: -- waived: not a finding (note)
- [x] Amano's turn toward menace is built up step by step: "if you're human" at 1320, then the voice that isn't hers at 1372. Nothing about Maria's or Inugami's true nature leaks. -- waived: not a finding (note)
- [x] Calling Daigo "Boss" (醍醐《タイショー》) at 0860 matches how the other scripts render it. -- waived: not a finding (note)

### s092-2
- [x] s092-1413 (also s092-1346 in part 1) - 豊島区―――廃屋 - The caption says "Toshima -- Abandoned House", but the same chapter's opening caption (s092-0001) reads "Toshima Ward -- Ikebukuro", and the polish pass made "Ward" game-wide. - "Toshima Ward -- Abandoned House" -- waived: D18, "Toshima Ward -- Abandoned House" is 192 px (box 168)
- [x] s092-1387 (>>*) - 喰われたくなかったら…無様に逃げ回ることだなッ - The style reference says "gonna" at most, used sparingly; "wanna" goes a step past that. It still fits the crude voice. - "If you don't want to get eaten, run around like the pathetic fools you are!!" (optional) -- fixed: "want to"

### s094-s096
- [x] s094-0118, s094-0438, s094-0615 - 美里 えェ… (yes, agreeing) - "Well..." makes her sound unsure. Elsewhere in the chapter (s094-0608, 0611, 0672, s096-0096) えェ is "Yes". - suggested EN: "Yes..." (0438: "Yes... I'm for it too.") -- fixed: Yes...
- [x] s094-0776 (`>>*`, narration) - し、 (a stray connective, likely a dead fragment between two copies of 0775/0777) - if the player sees it, a box with only "and," followed by "so for now, just this once..." reads oddly. - suggested EN: "..." or leave it, if the flow never reaches it. -- waived: stray fragment, tracked by the garbled-lines item (in-game check)
- [x] s094-0443 / s094-0734 - the same くうううゥゥゥゥゥゥ line in two branches - "Nnnngh..." in one and "Ooohhh..." in the other. - suggested EN: "Ooohhh..." in both (it's Ryuu being touched, not in pain). -- fixed: Ooohhh... in both

### s098-1
- [x] s098-0524 - 美里 「その方が、いいものね…。」 - Two lines in a row now use "I suppose": "Yes... I suppose..." and then "I suppose that would be best...". - `That would be best, after all...` -- fixed
- [x] s098-0821 / 0825 / 0829 / 0837 / 1169 - 美里 「えェ…」/「そうね…」 - Still "Well...", which sounds doubtful. It hurts most at 1169, where it undercuts Komaki's "He'll come back for sure!!". This was raised in the earlier review and is not fixed. - `Yes...` -- fixed: Yes...
- [x] s098-1325 / s098-1480 - 美里 「そうね…。」 - Still "Well...", and the next line opens with "Well then, shall we go--", so the two clash. Not fixed. - `Yes... he would have.` -- fixed: You're right...
- [x] s098-1320 / s098-1475 - 小蒔 「《５人一緒なら》…だけどね。」 - Still `<if all five of us were together>`. The angle brackets look like the <Power> markup, but this is a quoted phrase. Not fixed. - `it'd be "if all five of us were together"... y'know.` -- fixed: quotes, as PS1
- [x] s098-0349 - 小蒔 「そういえば、そうだったね…」 - Komaki's line coming out of the El flashback still reads oddly ("Now that you mention it, that's right..."), because nobody mentioned anything. Not fixed. - `Oh yeah... that's right...` -- fixed: Oh, yeah... that's right...
- [x] s098-1368/1369 (`>>*` seam) - 天野 「あなたも、もう子どもじゃないんだから、少しはわかるでしょう？」 - "so you understand a little, don't you?" sounds flat for Amano, who is talking down firmly here. - `You're not a child anymore, / so surely you can understand that much?` -- fixed: 1369 only

### s098-2
- [x] s098-1586 / s098-1646 / s098-1747: the Japanese has `！！` after a question. Our English writes "?!" here but "!?" everywhere else in the chapter (1513, 1532, 1598, 1627). Suggested EN: "Why are you making that face!?" and "Why...? Why!?". -- waived: ?! and !? both standard, game-wide mix
- [x] s098-1501–1502: いつもスカしてるイイ子の壬生ちゃんならありえるな. The split reads a little stiffly ("from Mibu-chan, … / I'd believe it"). Suggested EN: "Yeah, Mibu-chan, Mr. Stuck-Up Goody-Goody, / I'd buy that. Hyahahahaha!!" -- waived: taste, reads fine

### s100-s102
- [x] **s100-0241/0242**: JP 「もしも、できることなら…、その馬鹿な君たちの仲間に、/ 僕も…、会ってみたかったよ…」 (if I could, I'd have liked to meet that idiot friend of yours too). The EN leaves "that idiot friend of yours" dangling, then picks it up again with "him", so Mibu's dying-sounding beat reads clumsily. Suggested EN: 0241 "If only I could have... that idiot friend of yours..." / 0242 "I would have... liked to meet him too..." -- waived: fragmented dying speech reads fine
- [x] **s100-0049 / s100-0144 / s102-0021**: The same Yatsurugi laugh ハーッハッハッハッ is spelled three ways: "HA HA HA HA", "Hah hah hah hah", "Ha ha ha ha ha". Suggested EN: pick one spelling for all three (e.g. "Ha ha ha ha!!"). -- fixed: ha ha ha ha (0049, 0144); 0021 keeps its five
- [x] **s102-0041**: The emphasis dots on あ《・》の《・》男《・》 are lost. In s100-0059 the same marking became "BOY", so this should match. Suggested EN: "THAT man told me so. Soon--" -- fixed
- [x] **s102-0034 / s102-0053**: The emphasis dots on 同じ側《・》 are lost too. This is Yatsurugi's "same side" taunt. Suggested EN: "You were always on the SAME side as me." / "The day you guys come over to MY side..." -- fixed: SAME side in both
- [x] **s100-0128**: The JP has no subject, and the next line says おでら (us). "If I do in Mibu here" clashes with "think a lot more of us". Suggested EN: "Guhihihihi. If we do in Mibu here," -- fixed: we (as PS1)

### s104
- [x] s104-0425 - 美里 「そうね…。」 agreeing with Daigo's "this could get troublesome" - "Well..." doesn't contradict anything, but it sounds hesitant where she is agreeing. This is the same そうね family as 0433 and 0837. - `Yes...` (0426 "I have a bad feeling about this..." follows on) -- fixed
- [x] s104-1004 (`>>*`) - (narration) 「、あたし～、そろそろ行くわね～。」 - This carries over from the earlier review and is unchanged. The words are Urami's, but the line is tagged as narration, and the Japanese opens with a stray comma. It duplicates 1002 (probably a branch). Check that the box doesn't show her line with no name. - keep `I'll~ be going now~` -- waived: stray fragment, tracked by the garbled-lines item (in-game check)
- [x] s104-0732 (`>>*`): the earlier Minor is applied ("Bet you trained by jumping over growing plants as a kid"). Kisaragi's "I didn't..." still lands. No action. -- waived: not a finding (no action)

### s106-1
- [x] s106-0609, s106-0985 - 秋月 ふふふ - Akizuki laughs "Fufu" here but "Hee hee" in s160-0123. D36 wants one spelling per character, and the house rendering of hiragana ふふふ is "Hee hee". - "Hee hee... When I look at you," / "Hee hee. I know." -- fixed
- [x] s106-0793 to 0794 - (new NDS line, then old PS1 line) 安倍晴明様の直系である御門家と蘆屋道満殿の子孫である阿師谷家 / 平安の時代、おふたりは… - 0793 now ends by naming the two families, so "the two" in 0794 reads as the families. In the Japanese, おふたり means Seimei and Douman. - 0794: "In the Heian era, those two men were the twin pillars of Onmyoudou." -- fixed
- [x] s106-0207, s106-0988, s106-1083 - 中央区―――浜離宮恩寵庭園 / 江東区―――富岡八幡宮 - The captions use different formats. 0089 is "Chiyoda Ward -- Hibiya Park", 0207 drops the ward, and 0988/1083 say "Koutou" without "Ward". - "Chuuou Ward -- Hama-rikyuu Gardens" / "Koutou Ward -- Tomioka Hachimangu" -- waived: D18, Ward forms 192-204 px (box 168)
- [x] s106-0953, 0958, 0966, 0974, 1063, 1175 (also 1055 "And--,") - ―――。 - Some cut-offs end in "--." with a stray period (or "--," in 1055). Elsewhere the mechanic is a plain "--". - "then I--" / "Mikado--" / "No--" / "As you wish--" / "Indeed--" / "And--" -- waived: D33, JP ―。/―、 = "--." / "--,"
- [x] s106-0713, 0755, 1080, 1191 - 伊周 うふん - Tomoaki's coo is spelled three ways: "Mmm-hmm", "Mmm" and "Mm-hmm". The 1080 and 1191 pair are the same line in two branches, but they read differently ("I'll have you all... die for me" against "why don't you all die for me"). - Use one spelling, e.g. "Mm-hmm", and make 1191 match 1080. -- fixed: Mm-hmm; 1191 = 1080
- [x] s106-0099 to 0101 - その土地柄、/ …子どもたちが多く通う、/ …一貫性の学校 - In Japanese this is one sentence across three boxes. The NDS line 0100 closes it early with "go there.", so 0101 starts over. It reads fine, it's just a little choppy. - 0100: "a lot of children from families that were once nobility or held peerages go there, and"; 0101: "I think it runs straight through from kindergarten to high school." -- waived: taste, reads fine

### s106-2
- [x] s106-1271 - JP: 待ってるわよ～ん (campy drawn-out "I'll be waiting~n") - The EN drops the drawn-out camp ending, so Tomoaki's queeny sign-off goes flat next to "Oh-ho-ho-ho-ho!!" - suggested EN: "Oh-ho-ho-ho-ho!! I'll be waaaiting~!" -- fixed (and twin 1209)
- [x] s106-1276 - JP: まさか、こういうことが度々あるのか？ - "Don't tell me ... happens often?" pairs a statement with a question mark and reads awkwardly - suggested EN: "Wait, does this sort of thing happen often?" -- fixed (and twin 1214)

### s108-s110
- [x] s108-0020 - 消えちゃった (Tomoaki teleports away carrying Douma) - "He" leaves out Douma; both of them vanish - "They vanished..." -- fixed: They vanished... (as PS1)
- [x] s110-0010, 0028, 0032, 0041, 0042, 0045, 0050, 0054, 0056, 0066 (flashback / Ryuuzan's story) - dash followed by a comma or period ("That brat--,", "Let's see--.", "Even so--,", "------.") - the style elsewhere ends on a bare dash - "That brat--", "Let's see--", "Even so--", "...once more------" -- waived: D33, JP ―。/―、 = "--." / "--,"
- [x] s110-0703 - 龍山のジジイ - "old man Ryuuzan"; everywhere else Kyouichi says "the old geezer" (s108-0027/0089/0155) - "I know what the old geezer Ryuuzan said yesterday, but..." -- fixed

### s112-s114
- [x] **s112-0108/0109** - 醍醐「東京を……、」 / 小蒔「護っているモノ…？」 (the two echo Eri's question as one sentence split between them) - This is the old Minor, still not fixed. "Tokyo is......" / "...protected by something...?" reads stiff and doesn't echo 0106. - **"What protects......"** / **"...Tokyo...?"** -- fixed
- [x] **s112-0090/0092** - るぽないたあ → ルポライター (Doushin mangles the word, Daigo corrects him) - The garble is now "repo-writer" but the correction is "freelance reporter". The correction should echo the garble so the joke lands. - 0092: **"By any chance, do you mean a reporter, Sensei?"** (or a garble built on "freelance", e.g. "free-lunch writer") -- fixed: "reporter"
- [x] **s114-0171** - 何もかも―――な。 (after "But it is too late now.") - "For all of it--" doesn't quite follow from the line before. - **"For everything--"** or **"Too late for everything--"** -- fixed: Too late for everything-- (as PS1)
- [x] **The one NDS-only line, s112-0203:** "But in the end, over all those long ages," reads on into 0204-0205 in Doushin's voice. -- waived: not a finding (note)
- [x] **Old Minor s112-0545** is now fixed ("Yes..."). -- waived: not a finding (note)
- [x] **Voices hold all chapter:** -- waived: not a finding (note)
- [x] **Jokes and callbacks land:** -- waived: not a finding (note)
- [x] **Reveals land where the script puts them:** the Vessel of Kouryuu, Genma's son, the Vessels of Light and Shadow, Yagyuu's name. -- waived: not a finding (note)
- [x] **Expected repeats:** the doubled Ryuu and Doushin explanations of Kidou in s114 are alternative branches, as are the doubled lines in s112 (0420/0466, 0567/0568). -- waived: not a finding (note)

### s116
- [x] **s116-0330** - `{pr26}―――。` - stray period after the dash ("{pr26}--."); every other girl's opening line has none. - `{pr26}--` -- waived: D33, JP ―。 = "--."
- [x] **s116-0973** - `{pr13}に嫌われたら、マリィは…` - Marie says both "me" and "Marie" in one sentence. Elsewhere she uses "I" only where the Japanese drops the subject. - `If {pr13} hated Marie, Marie would...` -- fixed
- [x] **s116-1017 (`>>*`)** - `週に一度だけＴＶで会える、憧れのヒーロー` - "...and the hero I could only see on TV once a week..." has no verb until the next box, so it reads oddly. - `It's like when I was little, waiting for the hero I could only see on TV once a week...` (1018 then: `I'd get so excited. It feels kind of like that.`) -- fixed
- [x] **s116-1021** - `あはッ、やっぱり～！？` - "I knew it!?" copies the Japanese `！？` and reads off in English. - `Aha, I knew it!` -- fixed
- [x] **s116-0606** - `あたし…あの日、あなたと出会ってから` - Fujisaki's hesitation is dropped in a soft, halting scene. - `I... ever since the day I met you,` -- fixed
- [x] **Scene captions** - formats don't match: -- waived: not a finding (captions ruled D18/D33)

### s118-1
- [x] s118-1375 (NDS) - いまいち的を射《え》んな (Daigo: what she says is hard to pin down) - "never quite hits the mark" sounds like he means Urami is *wrong*. The next line is Kyouichi's "Normal folks like us can't understand what she says", which follows from "hard to follow", not "wrong" - "I can never quite tell what she's getting at." -- waived: ruled in line review (polish.md line 6): 的を射んな = doubt, "hits the mark"
- [x] s118-0582 (NDS) - 去年までのオレには想像もつかなかった - "the me of last year couldn't have imagined it" is stiff for blunt Yukino - "Heh heh, a year ago I never could've pictured this..." -- fixed
- [x] s118-0922 (NDS) - 夢の時間は、もう、おしまい、ね - "Dream time is over now, I guess" reads a little flat for Amano's wistful close - "Well... the dream's over now, isn't it." -- fixed: The dream is over now, isn't it.
- [x] Kyouko's laugh is spelled two ways in this chapter, against the one-spelling-per-character rule (D36). In her Christmas scene ふふッ/ふふふ is "Hehe" (0187, 0199, 0201, 0220, 0224, 0243). In the school scene it is "Hee hee" (1313, 1318, 1322) - pick one. -- fixed: Kyouko "Hee hee" (s116, s118, s076, as PS1)
- [x] Marie's エヘヘ is "Ehehe" in 0615, 0635, 0654 and 0663, but "Hehehe" in 0631 and 0674 - make them all "Ehehe". -- fixed: Ehehe (s116 too)
- [x] Closing dashes are punctuated two ways: "------." in 0233, 0656, 0679, 0739, 0759, 0816, 0834 and 1137, but bare "------" elsewhere - drop the period. -- waived: D33, JP ―。 = "--."
- [x] **NDS-new lines:** 0309, 0379, 0448, 0478, 0636, 0683, 0744, 0819, 0974, 1022, 1203, 1277, 1281, 1285, 1295, 1341, 1413 and 1458 join the PS1 lines cleanly, with the same voices and names. -- waived: not a finding (note)
- [x] **Hidden reveal:** Sera describes the "red uniform" person as "they", so who it is stays hidden. -- waived: not a finding (note)
- [x] **Callbacks:** Maria's "wall" (1002 → 1069) and "can't take my eyes off you" (1007 → 1075) both land, as does Kyouko's "chasing" (0218 → 0962-0963, echoed by Amano). -- waived: not a finding (note)
- [x] **Comedy:** Kyouichi's falsetto jab and his "I like you, man" bit land. -- waived: not a finding (note)
- [x] **Voices:** consistent all chapter: Maria's "Fufufu" (D25), Urami's "~", Marie in the third person, Hinano formal. -- waived: not a finding (note)

### s120
- [x] s120-0442 - あ、ああ… (Daigo, caught off guard after Komaki asks "What is this place?") - "Y-Yeah..." doesn't answer a "what" question, so the exchange doesn't read on - "Oh, uh..." -- fixed: "Oh, uh..."
- [x] s120-0086 - わからないトコロが多くて／とまどうかもしれないから - "confused" comes right after "confused" in 0085 - "There will be plenty he doesn't know, so he may feel a bit lost." -- fixed
- [x] s120-0028 - しっかりして (Misato) - "Hold still" doesn't fit a girl who is thrashing and screaming; the Japanese means "hang in there" - "Hang in there. I'll treat your wounds right--" -- fixed
- [x] s120-0290 - 尋常じゃなかったぜ――― - "panic---" uses three hyphens; the style rule is `―――` -> `--` - "She was in a real panic--" -- fixed: panic-- (also s004-0083, s156-0083)
- [x] s120-0346 - 亮《・》一《・》 (the dots stress the name) - the stress is lost; elsewhere these dots became caps (HAUNTED, PROPERTY, THEM). Optional: it marks the later enemy Karasu - "Let's go, *Ryouichi*." or leave as is. -- fixed: RYOUICHI (caps, as PS1)
- [x] s120-0721 - な、なにをするのじゃ！！ - "?!" here; the rest of the game uses "!?" - "Wh-What are you doing!?" -- fixed
- [x] The 6 lines new in the NDS port (0190, 0226, 0584, 0593, 0602, 0603) all read on from the lines around them and keep the voice: Kyouko's sass, Sakuma's crude "nurse nee-chans" (follows the nee-chan ruling), Sayo's soft nurse-dream speech. -- waived: not a finding (positive note)
- [x] The time-reversal replay matches the prologue word for word on the name-kanji lines (0103, 0122 = s002). -- waived: not a finding (positive note)
- [x] Maria laughs "Ufufu" (D25). Misato laughs "Hee hee". -- waived: not a finding (positive note)
- [x] Speakers, honorifics and `{pn} {pm}` order are right throughout. -- waived: not a finding (positive note)
- [x] Shirou turning into archaic, menacing speech (0663–0667) and the two wake-up branches (Sayo with {pr24}, Misato with {pr01}) both follow the Japanese. -- waived: not a finding (positive note)
- [x] Nothing gives a later reveal away. -- waived: not a finding (positive note)

### s122-1
- [x] **s122-0810** (`>>*`) - JP なによォ～、こう見えても… (Hongou pouting) - Still opens with "Hey,", which flattens the pout before her hammy line 0811. Not fixed from the last review. - suggested EN: `Whaaat? I may not look it, but I'm a big hit with the local kids!` -- fixed
- [x] **s122-1165** - JP マリアセンセーに会って…約束したんだ - Still has Komaki saying "I ran into… and I promised". Misato made the promise (0981) and all three girls were there. Not fixed. - suggested EN: `Actually, we ran into Maria-sensei at school earlier, and we promised to wait until Sensei got here.` -- fixed: we ran into / we promised (1165/1166)
- [x] **s122-1124 / s122-1182** - JP アルバム - 0273 and 0930 now both say "yearbook", so the main conflict is gone. 1124 and 1182 still say "the album", which reads fine but could match. - suggested EN: `…editing the yearbook` / `(May the yearbook get finished safely...)` -- fixed
- [x] **s122-0536** (`>>*`) - JP 子どもたちに夢を与えないか - "give the kids a dream" is still a bit stiff. Optional change: `…and give the kids something to dream about!?` -- fixed
- [x] 0797 now says "my little brothers", which matches 1071. -- waived: not a finding (positive note)
- [x] 0857 now says "midnight tonight", which matches 0611, 0636 and Hinano's "it is finally tonight" (1103). -- waived: not a finding (positive note)
- [x] Urami keeps her ~. -- waived: not a finding (positive note)
- [x] Alan keeps his broken English ("Kyochi"). -- waived: not a finding (positive note)
- [x] Ryuu keeps his dialect. -- waived: not a finding (positive note)
- [x] Mikado stays haughty. -- waived: not a finding (positive note)
- [x] Fuyou stays flat and formal. -- waived: not a finding (positive note)
- [x] Yagyuu stays archaic and menacing. -- waived: not a finding (positive note)
- [x] Maria's laugh is "Fufufu" throughout, per D25. -- waived: not a finding (positive note)
- [x] Alan's "Himehajime". -- waived: not a finding (positive note)
- [x] Ryuu's car pun ("revved up"). -- waived: not a finding (positive note)
- [x] Kyouichi's graduation wish, and Kyouko guessing it. -- waived: not a finding (positive note)
- [x] Kyouko's "you've still got another year" jab. -- waived: not a finding (positive note)
- [x] 1321 picks up Sayo's "seeing something you shouldn't be able to see" (1267). -- waived: not a finding (positive note)
- [x] Komaki's "Shinjuku, where Magami is" (0822) answers Kyouichi's 0455. -- waived: not a finding (positive note)

### s122-2
- [x] s122-1440 - あの男は天龍院高校で《陰の器》を手に入れていた - The English in `script/en/s122.json` has two hard breaks, so it is three rows ("that man had already obtained / the <Vessel of Shadow> / at Tenryuuin High."). That goes over `MAX_ROWS=2`. Line breaks aren't a story concern, but the build or visual QA should check this one. - Suggested EN: remove the hard breaks and let the build wrap it: "that man had already obtained the <Vessel of Shadow> at Tenryuuin High." -- fixed: breaks dropped (as PS1), build wraps

### s124-s136
- [x] s136-0059 / s136-0060 - 京一兄ちゃん - Written "Kyouichi nii-chan" with no hyphen. The only other name plus address term in script/en is hyphenated ("Aoi-oneechan", s144-1264). - "Kyouichi... Kyouichi-niichan!!" / "I'm gonna get strong!! Just like you, Kyouichi-niichan--" -- fixed: Kyouichi-niichan (as PS1)
- [x] s134-0617 / s136-0018 vs s134-0111 - おっさん said to the same punks - Kyouichi calls them "mister" at 0111 and "Old man" later. 0111 "Hey, mister--" is also a nice echo of young Kyouichi's line at 0172. Using one word all scene keeps that echo. - s134-0617 "Mister... knock it off already." (or make 0111 "Hey, old man--") -- fixed: 0111 "Hey, old man." (matches 0617/s136-0018)
- [x] s134-0134 vs s134-0598 / 0612 / 0622 - Punk B's けけけ laugh - Written "Keh heh heh heh." once, then "Kekekeke" everywhere after. - s134-0134 "Kekekeke." -- fixed
- [x] s134-0666 `>>*` (narration) - 顔も / - "Even the face" is a cut-off fragment, and the Japanese is a fragment too. It sits right before Kyouichi's attack. Check in game whether it shows and what it continues into. If it is never seen, ignore it. -- waived: stray JP fragment, tracked by the garbled-lines item (in-game check pending)
- [x] s134-0561 `>>*` - 時代錯誤な奴が他にも… - Accurate but stiff for Kyouichi. - "What gets me is there's another old fossil out there who talks like that." -- fixed
- [x] s124-0306 / 0323 - 京一 おうッ - "Got it." is flat for Kyouichi's rallying shout. (PS1 line, polish only.) - "Yeah!" -- fixed: "Ready!" (PS1 S22_2-0306)
- [x] The new NDS lines join the PS1 lines cleanly. Daigo's "a mere 300 years" (s126-0109) sets up Yagyuu's "MERE... you say?" (0111). The s128-0023–0040 flashback to Shirou and Jill follows on from Daigo's "I've heard those words somewhere before." -- waived: not a finding (positive note)
- [x] The master's lines (s134-0410–0414) come back word for word in Kyouichi's farewell to Akira (s136-0052–0056). The "BOY" emphasis is kept at both s134-0011 and s134-0023. -- waived: not a finding (positive note)
- [x] Maria's farewell keeps Fufufu/Fufu per D25, and the scene keeps its full weight. Misato and Maki laugh "Hee hee". Voices hold across all of s124's branches. -- waived: not a finding (positive note)

### s138-s142
- [x] **Earlier Minor findings, status:** -- waived: header, not a finding
- [x] **s138-0234**: か・っ・こ・付・き・の《転校生》. "BRACKETS and all" in caps is still there and reads oddly. Suggested EN: `Either way, he's a <Transfer Student>, brackets and all...` -- waived: D33 keeps caps emphasis for the emphasis dots
- [x] **Dash followed by punctuation**: these lines still end "--." or "--,": s140-0036 "Only human, after all--.", 0043/0044 "You too------, / and me too------.", 0078, 0088, 0089, 0109, and s138-0373 "{pr29}--. Don't. Trust. Her." s138 mostly uses a bare "--". Suggested EN: drop the trailing `.`/`,`. For 0043/0044: `You--` / `and I, too--`. -- waived: D33 (JP ―。 = "--.", dash runs keep the JP length)
- [x] **s142-0124/0125**: JP 私たち―――、真神学園の卒業式に―――. The EN "We-- / to the Magami Academy graduation ceremony------" is still stilted, and Misato's farewell beat falls flat. Suggested EN: `Let's go--` / `to our graduation ceremony at Magami Academy--` -- fixed: "To our-- / graduation ceremony at Magami Academy------" (PS1 wording, D33 dashes)
- [x] **s142-0129**: the narration line 「壬生」 is still "(untranslated)". It is probably a stray tail record. Check that the game never shows it; if it does, give it a string. -- waived: stray tail record, same as the garbled-lines item (in-game check pending)
- [x] **Narration tense**: present and past still mix. The NDS lines s138-0776 ("appeared") and 0786 ("watches") do it, and so do the PS1 lines nearby (s138-0364/0365, 0831). It doesn't break anything; polish only. -- waived: reviewer says nothing breaks; tense follows the PS1 narration
- [x] **s138-0682 vs 0686/0697**: the same うふふふふ～ is "Hee hee hee hee~" in one line and "Hee hee hee~" in the others. Trivial; pick one. -- waived: trivial, same laugh spelling (D36), count only
- [x] The "kin" thread holds (s138-0267/0269/0305/0772/0873). -- waived: not a finding (positive note)
- [x] The cherry-blossom and promise callbacks land (s138-0205, 0437, 0517, s140-0076–0092). -- waived: not a finding (positive note)
- [x] Misato's argument with Inugami (s138-0505–0517) keeps its weight. -- waived: not a finding (positive note)
- [x] Kyouichi's branch replies in s142 keep his voice. -- waived: not a finding (positive note)

### s144-1
- [x] s144-1054, s144-1056 - うふふ(ッ) - Fujisaki's うふふ is "Fufu" here. Elsewhere in the game it is "Hee hee" (s022, s028), and this chapter's 1013 ふふふ is "Hee hee" too. That breaks D36 (one laugh spelling per character; D25 "Fufu" is Maria only) - "Hee hee, so that face is your answer, {pr06}." / "Hee hee, so we're just... friends, huh." -- fixed: Fujisaki Hee hee (D36)
- [x] s144-0941 - いくらなんでもその言い方はないでしょッ！！ - "Even so" still makes no sense here - "Excuse me!? That's way out of line!!" -- fixed
- [x] s144-1344/1345/1346 (`>>*` in the middle) - "be my… / a hero who… / keep being that kind of hero" says "be" twice and "hero" twice - 1346: "that's the kind of hero I want you to stay, okay...?" -- fixed: 1346 "stay just like that, okay...?"
- [x] Punctuation: a full stop after "--" still in 1057, 1058, 1065, 1167, 1272, 1287, 1291, 1295, 1323, 1324, 1347; drop it. -- waived: D33 (JP ―。 = "--.")

### s144-2
- [x] s144-1604 - 誰かを―――自分さえも - the stray space in "someone-- even themselves" is still there - `They can't live without hurting someone--even themselves.` -- fixed (and s026-0559)
- [x] 1523: double period fixed. -- waived: not a finding (already fixed)
- [x] 1583: "Hee hee hee... Of course." fixed. -- waived: not a finding (already fixed)
- [x] 1615/1697: "Fufufu" now follows the D25 ruling (フフフ = Fufufu, Maria only), so it's right. Amano's "Hee hee hee" stays hers under D36. -- waived: not a finding (rulings hold)
- [x] 1438/1569: capitals for emphasis dots are used the same way throughout, so not a problem. -- waived: not a finding
- [x] Maizono's tail: sweet. -- waived: not a finding (voice note)
- [x] Fuyou: formal and archaic, "-sama". -- waived: not a finding (voice note)
- [x] Hirasaka: soft and wistful, "Nii-san". -- waived: not a finding (voice note)
- [x] Amano: crisp and teasing. -- waived: not a finding (voice note)
- [x] Maria: warm, "{pm}-kun", "Fufufu". -- waived: not a finding (voice note)
- [x] Inugami: terse, "Heh". -- waived: not a finding (voice note)

### s146-s148
- [x] s146-1283 - 止めろ…{pm}くん (Higa) - Higa calls the hero plain "{pm}" everywhere else, so "-kun" here jars. The Japanese has くん, probably carried over from Satomi's line in the same slot of the other branch (s146-1199). - "Stop... {pm}." -- waived: JP has くん; kept faithful
- [x] s146-0333–0477 vs s146-0932–1150, s148-0055+ - Narutaki's voice - In the park scene he uses contractions ("I can't tell you myself", "I'm moving to deal with it"). From the dojo scene on he drops them ("I am", "cannot", "do not"), though s148-0074, 0079 and 0084 slip back ("They're", "don't", "Don't"). Not a real break, but the polish pass could make him consistent. -- waived: taste, voice not broken
- [x] s146-0222, s146-0882 - 明日香学園(高校)正門前 - "Asuka Gate" reads like a place name. - "Asuka Front Gate -- After School" -- waived: D18 (Asuka Front Gate caption 180 px, box 168)
- [x] s146-1151 - 明日香学園校庭―早朝 - "Asuka Academy -- Dawn" leaves out the schoolyard and breaks the "Early Morning" wording used in other captions. - "Asuka Schoolyard -- Early Morning" -- fixed: "Asuka Schoolyard -- Dawn" (Dawn = house 早朝; also s152-0108/0218)
- [x] s146-1047 - 何故、三山国王の岩戸を閉じたのじゃ！！ - It is a question but ends "!!". - "Why did you close the rock gate of Sanzan Kokuou?!" -- fixed
- [x] Dash punctuation - s146-1058 "eternity------,"; s146-1072 "Let's see--."; s146-1076 "with me--."; s146-1085, 1086, 1089 "--,"; s146-1094 "------."; and stray spaces in s146-0613 "dirty-- that too", s146-0623 "defendant-- Satoru Sanokusa--", s146-0676 "Look-- {pm}-kun". - Use a bare "--" with no extra punctuation, and close up the spaces. -- fixed: stray spaces closed; dash + 、/。 kept (D33)
- [x] Emphasis dots (傍点) - Some become caps (s146-0607 PROPERLY, 0916 SOMETHING, 0893 HIM, 1037 OPPONENT, s148-0090 MAJIN). Others don't (s146-0297 "up until yesterday", 0453 "it", 0458 "something"). - Pick one convention, e.g. "That was you--up until YESTERDAY." -- fixed: YESTERDAY, IT, SOMETHING (D33 caps)

### s150-s152
- [x] s152-0197: 神夷 thinks （願わくば、出逢い、その力を貸してやれ―――）, a hope aimed at the boy he once trained. "If only you'd meet him..." sounds like regret, as if it can't happen. Suggest: `(I hope you meet him, and lend him that strength of yours--)` -- fixed

### s154
- [x] s154-0727 - 杏子 フフフッ… (sly laugh before asking to walk home) - "Fufufu..." is Maria's laugh (D25) and makes Kyouko sound like her; the same line in s002 (s002-0731) and Kyouko's other laughs here (0399 "Hee hee!", 0731 "Hee hee.") use "Hee hee" - "Hee hee..." -- fixed (= s002-0731; D25 Maria only)

### s156-s164
- [x] s160-0196, s160-0197 - お前も、さらりとキツイ事をいうねェ / マサキが無事だったんなら - The Japanese tags these two lines 御門, but the voice is Murasame's: the ねェ ending, he calls her "Masaki" where Mikado says 秋月様, and his "What?" in 0199 answers Mikado's silence in 0198. The tag is inline text, so players will see 【Mikado】 on Murasame's lines. Under the current policy (status.md: "speaker tags follow the Japanese") we keep it. If the user wants obvious tag errors in the original fixed, retag both lines to Murasame. EN text is fine as it is. -- waived: speaker tags follow the Japanese (policy)
- [x] s156-0034/0038/0056/0059 - ははは / はははッ - Daigo's laugh is spelled two ways: "Ha ha ha!" (0038, 0056) and "Hahaha!" (0059). D36 wants one spelling per character → "Ha ha ha!" throughout. -- fixed: "Hahaha" (Daigo's majority spelling, ~87 vs 41)
- [x] s160-0031/0115/0162/0245 - ふふッ / うふふッ / ふふふッ - Hongou's laugh is "Fufu" everywhere, which is consistent. But D36 makes hiragana ふふふ the house "Hee hee", with only Amano's ふふッ keeping "Fufu". Either record Hongou as another exception or change her lines to "Hee hee". Akizuki's ふふふッ (s160-0123) is already "Hee hee". -- fixed: Hongou Hee hee (D36 house; she had 4 Hee hee / 4 Fufu)
- [x] s160-0777 / s160-0807 - 天后芙蓉…参ります - "here I come" is too casual for Fuyou's formal voice → "Tenkou Fuyou... I shall engage." -- fixed
- [x] s158-0075/0076 - 博奕に興じたいがために…お供を断った事も…ね - "And that, to go gamble at Kisaragi-san's place, you feigned..." reads awkwardly → "And that you feigned urgent business to dodge escort duty, just to gamble at Kisaragi-san's place... that too." -- fixed
- [x] s164-0007 - 鬼道衆の下っ端か - "...Underlings of the Kidoushuu, are you." is an odd inversion → "...Kidoushuu small fry, then." -- fixed
- [x] s160-0132 - 御意――― - "As you command--" while every other 御意 is "As you wish" → "As you wish--". -- fixed
- [x] s160-0778, s162-0183 - Japanese fragment lines; both are already listed in docs/polish.md. They need the in-game check that they never show. If s162-0183 does show, use s162-0182's English. -- waived: garbled JP fragments, tracked by the garbled-lines item
- [x] The `>>*` seams read on in the same voice: s158-0021, the Ranger rollcall at 0257/0260, 0263/0264, s160-0041, the Kurosaki/Fuyou dialogue, s162-0150, s164-0017. -- waived: not a finding
- [x] Callbacks carry through: tart and tea (s158-0157 → s162-0165/0180), shion → "Remembrance", the Cour...age? / Friend...ship? / Hea...rt? echoes, and Fuyou's repeated "I cannot understand it". -- waived: not a finding
- [x] Akizuki's switch from 私 to 僕 lands ("I'll be... No. I AM-- Masaki Akizuki."). -- waived: not a finding
- [x] The s156 prologue replay matches the approved style-reference lines. -- waived: not a finding

### s166-s168
- [x] s166-0652 - 同じ目的を持つ《仲間》だ。なんて、いえるわけがない - This line was reworded since the last review but can still be read as "they aren't really comrades". The Japanese means he can't *tell her* that they are. - "(I can hardly tell her they're <comrades> who share my goal.)" -- fixed: "(As if I could tell her they're <comrades> who share my goal.)"
- [x] s166-0121 (>>*) - caption 北区―――骨董品店内 - The captions are still written three ways: 0041 "Kita -- …", 0121 "Kita Ward--Kisaragi Antiques" (no spaces), 0926 "Kita Ward -- Park". This was flagged last time and is not fixed. - 0121 "Kita Ward -- Kisaragi Antiques"; 0041 "Kita Ward -- Kisaragi Residence" -- waived: D18 (spaced 0121/0041 captions 180 px, box 168)
- [x] s168-0081 - caption 北区王蘭高校―――三年四組 - Still "Ouran -- Class 3-4", without the ward or "High". Flagged last time and not fixed. - "Kita Ward, Ouran High -- Class 3-4" -- fixed: "Ouran High -- Class 3-4" (ward does not fit, D18)
- [x] s168-0033/0034/0036, s166-0975/0976 - 使命 - These lines say "duty", but the same motif is "mission" everywhere else (0020, 0034, 0114, 0229, 0715-0716 "A mission to protect Tokyo"). s168-0034 echoes 0716 almost word for word, yet uses a different noun. - s168-0033 "I have a mission.", 0034 "An important mission--to protect Tokyo.", 0036 "To fulfill that mission..."; s166-0975/0976 "mission" -- fixed
- [x] s166-0218 - 噂通りね (memory echo of 0085 噂通りなのね) - The rest of the replayed speech (0219-0223) matches 0087-0093 word for word, but this line doesn't. 0085 says "So it's true, what they say..." and 0218 says "Just like the rumors say." 0226 "I'm the class rep, you see" also differs from 0099. - Match 0085: "So it's true, what they say..." -- fixed: 0218 "So it's true, what they say."; 0226 kept (JP differs from 0099)
- [x] Critical s166-0452: fixed. It is now "No one can tell what she's thinking. The <Cold-Blooded Woman>--". -- waived: not a finding (already fixed)
- [x] Important: there were none. -- waived: not a finding
- [x] Earlier Minor findings: -- waived: not a finding (heading)

### s170-s172
- [x] s170-0745 (`>>*`, narration) - 「でも / 思ってるのか？」, a fragment of 0740 - Still unfixed: "...you think?" makes no sense if it ever shows on screen. 0746-0749 repeat 0741-0744. - Suggested: "...you think you can win?" (or leave it if the line can't be reached). -- waived: garbled JP fragment, tracked by the garbled-lines item
- [x] s170-0028 - caption 都内植物園 - Still unfixed: it says "Botanic Garden", but 0061 and the callback at s172-0121 say "botanical garden". - Suggested: "Years Ago -- Botanical Garden" -- fixed: "Years Ago--Botanical Garden" (tight; spaced 180 px)
- [x] s170-0400 - 高見沢 「驚いたでしょォ？」 - Still unfixed: it has no "~", so it reads flat next to her other lines in this scene. - Suggested: "Bet you were both surprised~?" -- fixed
- [x] s170-0401, s170-0679, s172-0006 - 藤咲 フフフッ / ふふふッ / うふふ - Fujisaki laughs "Hee hee" at 0131, 0157, 0173, 0281 and 0284, but "Heh heh" in these three lines. D36 rules one spelling per character. - Suggested: "Hee hee, sort of." / "Hee hee. Well, let's go--" / "Hee hee. What idiots, seriously." -- fixed
- [x] s170-0092 (`>>*`) - 看護師 「―――ハイ。」 - The earlier "--Yes." is now "--Here you are.". That reads like handing something over, and 0094 ("Here's your receipt") repeats it; this ハイ acknowledges the payment. - Suggested: "--All right." -- fixed
- [x] **Callbacks:** the night-blooming flower (0034 → 0599 → s172-0081) and "the path I chose" (0055/0507 → new 0559 → 0735). "Wishes will surely come true" (0565 → s172-0049/0073) and "Kenbukan"/"Vice-Master"/"Master" also hold. -- waived: not a finding
- [x] **Glossary:** Darling at 0233 matches. -- waived: not a finding
- [x] **Voices:** Mibu stays cold and polite; Urami and Takamizawa keep their "~"; Hirasaka stays soft. -- waived: not a finding
- [x] **`>>*` lines:** 0047, 0111, 0184, 0233, 0404, 0445, 0453, 0467, 0475, 0559, 0597, 0678, 0717 and 0725 all read on cleanly. -- waived: not a finding

### s174-s178
- [x] `s174-0541` (Kirishima) - いえ, after Hongou's "Thanks" - still "No.", which reads as a refusal. This is unchanged from the earlier review. Suggested: **"No problem."** -- fixed: "Not at all."
- [x] `s174-0297` (narration, `>>*`) - lone ｗ - the English still shows a lone "w". It's probably a stray character in the original. Check in the game whether the box actually appears. If it does, either keep it to match the Japanese or blank it. -- waived: garbled JP fragment, tracked by the garbled-lines item
- [x] `s174-0018` and `s174-0640` now read "Yeah." -- waived: not a finding (already fixed)
- [x] `s178-0122` no longer has the bracketed gloss; it now says "declare it an official miracle, a <Benedict Phenomena>". -- waived: not a finding (already fixed)
- [x] Maria's laugh is "Fufufu" all through s178, following D25. -- waived: not a finding
- [x] `s178-0321` now has the spaced dash: "Magami -- 1F Hallway". -- waived: not a finding (already fixed)
- [x] `s178-0114` now says "her skill is SUPER first-rate". The caps carry the emphasis dots on 超, which is acceptable, so I'm no longer flagging it. -- waived: not a finding

### s180-s210
- [x] **s202-0034** – JP そうだ… (Inugami suddenly remembering the key) – "That's right..." reads like agreeing with someone, not recalling something – suggest "Oh, right..." -- fixed
- [x] **s180-0189** – JP じゃあな――― – "Later--." has a stray period after the dash – suggest "Later--" -- waived: JP has ―。, "--." per D33
- [x] **s180-0306** – JP ふッ – Inugami's same smirk is "Heh." at 0281 and 0293 but "Hmph." here – suggest "Heh." -- fixed
- [x] **s210-0066** (`>>*`) – JP 僕も自分の力で自分の街を――― – the 僕も ("me too") is dropped, though it echoes 0064 "I like my own town too" – suggest "I want to protect my town with my own strength too-----" -- fixed: "I too, with my own strength, my own town-----"
