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
- [x] **s002-0060**: 女生徒 へへへッ is now "Heh heh!", which is 3 へ but 2 hehs. Within this file, へへへッ comes out two ways. Komaki's lines (0122, 0134, 0141, 0178, 0191, 0210, 0212) use "Heh heh". Kyouichi's lines (0600, 1013, 1022, 1370 …) and s002-0111 へへへ―――ッ use "Heh heh heh", which is what D39's rule (one "heh" per へ) gives. The new line matches Komaki's spelling, so it reads fine next to her, but it doesn't follow the count rule. Should D39's count apply to everyone (the Laughs table has no row for へへへ except Kyouko's ヘヘヘ)? Suggested EN: "Heh heh heh! Tell us your blood type and birthday!" Or leave it and add a Laughs-table row that fixes へへへッ as "Heh heh" for non-Kyouichi speakers. -- fixed: "Heh heh heh!" (one "heh" per へ, as D39/the Laughs table; no row for this girl; matches her s002-0111)
- [x] **s002-0454, 0463, 0469**: Kyouichi へへッ → "Heh heh" matches D39's count, his line 0312 へへッ "Heh heh.", and his style row. They read on cleanly into 0455 etc. -- waived: not a finding (positive note)
- [x] **s002-1129**: "...they can live strong lives, too." keeps 強くも生きられる and fits Inugami's terse register. It follows 1128 ("people are weak") and leads into Maria's "Are you saying that's love?" Nothing about his true nature leaks. -- waived: not a finding (positive note)

### s004-s010
- [x] **s006-0021, s006-0027, s006-0177 - mid-line `―――。` - "--." is still there in the middle of a line.** "Wait up--. I said wait!", "Whatever--. Let's just hurry home!" and "...puts out--. Give it a read!" D39 only swept lines that trail off, so these clash with the ruling's intent. Suggest "Wait up-- I said wait!", "Whatever-- Let's just hurry home!" and "The paper our Newspaper Club puts out-- Give it a read!". The same "--," pattern appears at s006-0139, 0149, 0191, 0258 and 0266 and at s008-0116 and 0159, so it needs a ruling on whether to sweep them too. -- waived: owner ruling: D39 swept line-final "--." only; D33 keeps mid-line ―。 as "--." (27 lines game-wide) and ―、 as "--," (36 lines)
- [x] **s008-0113 - 校則違反に誘う - the EN has 4 manual ` / ` breaks in a 2-row box.** Suggest removing them so the build wraps the line: "Where in the world does anyone invite the Student Council president to break school rules?!" -- waived: hand-set rows (the box pages; validate ok); taste

### s018-s020
- [x] s018-0713 - 雨紋 あァ―――。 / ここは、共同戦線といこうか - "Yeah--." still keeps the period before the next sentence. The sweep only targeted trailing "--.", so this one may have been left on purpose. To match the rest - "Yeah-- Let's call this a united front." -- waived: owner ruling (mid-line "--.", see s006-0021)
- [x] s018-0330 / s018-0481 - 雨紋 へへへッ - Umon gets "Heh heh" for three へ. D39 only covers Kyouichi, but it is one "heh" per へ for everyone else on these lines - "Heh heh heh." -- waived: owner ruling: Umon's へへへ is "Heh heh" 7x (s018, s166) vs "Heh heh heh" 1x (s104-0730); one spelling per character vs the D39 count
- [x] s018-0715 - 小蒔 へへへッ、よろしくッ - same count gap for Komaki - "Heh heh heh, glad to have you!" -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh", one spelling per character)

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

### s028-2
- [x] s028-1604: 怪我の功名 plays on Misato's "don't get hurt" (怪我), and "lucky blunder" loses that pun. It's fine as it stands; an optional alternative is "Well, guess that's what you'd call a happy accident." -- waived: optional (reviewer: fine as it stands)

### s030-s036
- [x] s030-0040 and s030-0153 - Komaki へへへッ - "Heh heh" gives two laughs for three へ. D39 counts one "heh" per へ, but only for Kyouichi, and the Laughs table has no Komaki へへへ row. This needs a ruling: either keep it as is, or use "Heh heh heh" to match the kana. -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh", one spelling per character)
- [x] s032-0325 and s032-0329 - Kyouko へへへッ - "Heh heh". The Laughs table gives Kyouko's ヘヘヘ as "Hehehe", but this kana is hiragana, so it is unclear which rule applies. Suggest "Hehehe" to match the table. -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh"; the "Hehehe" row is her katakana ヘヘヘ)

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
- [x] s044-0678 / s044-0682 - Komaki ヘヘヘッ / へへへッ - written "Heh heh". D39's one-"heh"-per-へ rule was swept for Kyouichi only, so Komaki's へへへ is not settled. The glossary's Laughs table has no "Komaki へへへ" row. - Either "Heh heh heh" for consistency with Kyouichi, or add a Laughs row for Komaki. -- waived: ruled (Komaki へへへ/ヘヘヘ = "Heh heh", one spelling per character)
- [x] s044-0693 - Komaki えへへへッ - written "Eheheheh". The Laughs table gives えへへへ = "Ehehehe". - "Ehehehe." -- fixed: "Ehehehe." (Laughs table)

### s050
- [x] s050-0363 - まったく…、京一並みに… - The rulings make もう = "Geez", but this まったく is also "Geez...". In the 0361-0363 Komaki rebuke it sits next to the branch replies 0367/0375 "Geez, {pr03}!!", so a player can see "Geez" twice in a row. 0372 まったくもう already reads "Honestly...". - suggested EN: "Honestly... You're as big a flirt as Kyouichi." -- waived: taste (D39 rules もう only; まったく = "Geez" is not wrong)

### s052-s054
- [x] s054-1125 - Komaki: ……もうッ (exasperated) - this line still says "Jeez". The D39 sweep missed it, so Komaki uses both spellings in this chapter: "Geez" at s054-0888 and "Jeez" here. - `......Geez.` -- fixed: "......Geez." (D39)

### s070-s072
- [x] **s072-0088–0091** (Amano narration). JP: 家宅捜索した結果、…それぞれ発見された. Problem: an unchanged line; the sentence starts with police doing the searching and ends in the passive "were found", so the bones and body hang off a clunky "and". Suggested EN: "...police searched the family's / Yagyuu Shinkage-ryuu dojo in Todoroki, Setagaya Ward, / and found many skeletonized human remains in the garden and the family head's body, dead under unnatural circumstances, in the dojo. / (0091 left empty or folded in)". If 0091 must keep its own text: "...in the dojo, / each turned up in the search." -- waived: grammatical compound sentence in the JP box order; taste

### s074-1
- [x] s074-0312: へへッ has two へ, so "Heh heh" is right. It fits Kyouichi's teasing voice after 0309–0310. -- waived: not a finding (positive note)
- [x] s074-0352: Komaki's もう = "Geez" is right. It also matches her other "Geez" lines in this file (0372, 0791, 0857, 1222). -- waived: not a finding (positive note)
- [x] s074-0547, s074-1473, s074-1540: the trailing "--." is now "--". The held beat is still there, and nothing around these lines was broken by the change (Marie's food offer leads into 0549 "For us...?"; Misato's thought about Fujisaki is cut off by 1474; her line about Umon leads into Amano's cry at 1541). -- waived: not a finding (positive note)

### s074-2
- [x] s074-1583: JP `美里 ]月日が流れるのが、あっというまだったわ…` is the same text as s074-1580, but the English differs. s074-1580 reads "The months just flew by...", while this NDS-only (`>>*`) line reads "The time went by in the blink of an eye...". Suggested EN: `Misato ]The months just flew by...` -- waived: stray fragment (`美里 ]`), garbled-lines item (polish line 18)

### s076-s078
- [x] **s076-0839** (Kyouichi へへッ…大根): "Heh heh, you lousy ham!!" Two へ, so two "heh"s; the style reference's へッ = "Heh" doubles to "Heh heh". Still cocky, and it leads straight into 0840 "take off that mask!!" without a break. -- waived: not a finding (positive note)
- [x] **s076-1028 / 1068** (Misato): "let's go------" without the period now matches the cut-off lines before and after it ("Look, that's------"). 1029 and 1069 are other branch replies, not a continuity jump. -- waived: not a finding (positive note)
- [x] **s076-1034** (Maria `{pr27}------`): the held call now leads into 1035 "I'm sorry for calling you away…". -- waived: not a finding (positive note)
- [x] **s076-1056 / 1101** (Misato "let's head out--"): the cut-off fits the next line breaking in ("--Oh, {pm}-kun.") and matches 1015 "shall we get going--". -- waived: not a finding (positive note)
- [x] **s076-1113** (Kyouichi 痛ッ―――): "Ow--" right after "Gwah!!". The gag with Kyouko still lands in 1114. -- waived: not a finding (positive note)
- [x] **s076-1146** (Inugami じゃあな―――): "Later--" is still terse and dry, in his voice. -- waived: not a finding (positive note)

### s080-1
- [x] s080-0351 - 小蒔 へへへ～ッ (she giggles that it went well for Aoi) - The D39 one-"heh"-per-へ rule (`docs/decisions.md`) is written for Kyouichi only. The glossary Laughs table has no row for Komaki's へへへ, so this line still reads "Heh heh!" for three へ. Either rule on it or leave it - suggested EN: "Heh heh heh! Good for you, Aoi!!" -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh", one spelling per character)

### s080-2
- [x] s080-1510 (the only `>>*` line) - JP is a stray narration piece, `　　　　戻ってきたみたいだしねッ。` ("…looks like they've come back!"). It is a leftover copy of the end of s080-1433, and the block after it (1511+) repeats the staff-room scene, so the player probably never sees it. - The English adds "besides," which is not in this piece: それに is in s080-1432, already translated as "And------". It also starts with a lowercase letter, and its wording doesn't match the line it copies ("looks like the other two are back too!"). If it ever showed, it would read as a broken sentence. - Suggested EN: `looks like they've come back!` (or the s080-1433 wording, if the extra words fit). -- waived: ruled in line review (polish line 13); stray tail, none shows in game (polish line 18)
- [x] Kyouko 1413–1426 carries on from s080-1 (the "Miss Kyouko Tohno" sentence is split across two lines and still reads on). Her voice stays sassy. -- waived: not a finding (positive note)
- [x] Inugami's branch replies stay dry and gruff: "Hmph", "you lot", "greenhorns". -- waived: not a finding (positive note)
- [x] Maria: "Fufufu" in every line, follows D25. The センセイ line becomes "I". -- waived: not a finding (positive note)
- [x] Misato: "Hee hee" for うふふ, follows the laugh table. -- waived: not a finding (positive note)
- [x] Kyouichi and Daigo stay in their usual voices. -- waived: not a finding (positive note)
- [x] No continuity breaks between branches and no late reveals given away. -- waived: not a finding (positive note)

### s082-s084
- [x] s082-0197 - 紅井 へへへッ - The kana has three へ but the English has two "heh". D39 counts one "heh" per へ (ruled for Kyouichi, kept consistent here). - "Heh heh heh, {pr14}. Here, this is for you!" -- fixed: "Heh heh heh" (Red's へへへ was "Heh heh heh" 3x / "Heh heh" 2x; one spelling per character, count per へ; also s160-0421)

### s086-1
- [x] s086-0042 - ヘへヘッ (Kyouichi, three へ) - EN is "Heh heh", but D39 gives one heh per へ. The kana mixes katakana ヘ and hiragana へ, so the D39 sweep probably missed it. - "Heh heh heh," -- fixed: "Heh heh heh," (D39); a scan found the other Kyouichi misses, also fixed: s050-0123, s116-0029, s122-0148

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
- [x] s104-0018 - 五光ッ―――。俺は、コイコイしないぜ。 - Decision D39 says "--." becomes "--", but this line still has "Brights--." in the middle. The sweep seems to have caught only lines that end on "--.". - `Five Brights-- And I'm not calling koi-koi.` -- waived: owner ruling (mid-line "--.", see s006-0021)
- [x] s104-0133 - えへへへへ… (Kyouko) - The laughs table keeps the kana count: えへへへ is "Ehehehe", so four へ should give "Ehehehehe". - `Ehehehehe... Good day to you all!!` -- fixed: "Ehehehehe..." (Laughs table count)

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
- [x] s116-0069 (へへッ) and s116-0079 (へへッ): "Heh heh" follows D39 (one "heh" per へ). It fits Kyouichi's teasing voice. Both are alternative replies to the hero picking who to spend Christmas with, so the repetition is fine. -- waived: not a finding (positive note)
- [x] s116-0330 (`{pr26}―――。`): "{pr26}--" follows D39 (no "--."). It leads straight into Kyouko's rejection in s116-0331 to s116-0334. -- waived: not a finding (positive note)
- [x] I read the changed lines with the lines around them (s116-0065 to 0083 and s116-0325 to 0335) and found nothing to flag in that range. -- waived: not a finding (positive note)

### s118-2
- [x] s118-1656, s118-1657 (`>>*`, narration) - JP is leftover tails of other lines: 「ぞ、{pr02}！！」 is the end of 1655 and 「挨拶にいかんとなァ」 is the end of 1576 - the EN copies the tails ("go, {pr02}!!" / "have to go pay my respects."). They sit between Daigo's "Let's go" and a repeated block, so they're probably never shown. If they can be shown, a narration box with half a sentence reads as broken. Suggested: check whether they can show; if they can, use the full lines ("Let's go, {pr02}!!" / "I ought to bring them some fine sake when I pay my respects.") or keep them as they are if they're dead data. -- waived: stray fragments, same class as the garbled-lines item (polish line 18)
- [x] s118-1565 - 美里もいうようになったな (Kyouichi speaking to Misato) - the third person "Misato's learned…" feels slightly off when he says it to her face. Suggested: "Heh heh, you've learned to talk back, Misato." -- waived: faithful (the JP is third person too)
- [x] s118-1637 / s118-1718 - Rikudou's フフフ is rendered "Hee hee" per the "others" row of the Laughs table. It's correct under the ruling but soft in the middle of a menacing speech. No change unless the controller wants a Rikudou row (e.g. "Heh heh heh", the same as her ククク). -- waived: D36 (characters other than Maria keep their own laugh)

### s120
- [x] **s120-0482** (Kyouichi, へへへッ、かわいいよなァ → "Heh heh heh, she's so cute."): one "heh" per へ, as ruling D39 requires. It now matches his "Heh heh heh." at s120-0499 in the next scene, so the chapter is consistent. -- waived: not a finding (positive note)
- [x] The voice still fits his style-reference row (cocky, slangy, "Heh"), and the lines before and after (0481 the pinup, 0483 "Hm...?") read on without a break. -- waived: not a finding (positive note)

### s122-1
- [x] **s122-0148** - ヘヘヘ、心配すんなよ、ジジイ - Kyouichi's へへへ has three へ, so under D39 it should be three hehs. The line has "Heh heh". - "Heh heh heh, don't worry, old geezer." -- fixed: "Heh heh heh, don't worry, old geezer." (D39)
- [x] **s122-0555** - まったく、あいつらも… - Kyouichi says "Jeez" here, but every other Kyouichi まったく/ッたく in this chapter uses "Geez" (0330, 0348, 0389, 1295). - "Geez, those guys oughta just do it on their home turf," -- waived: taste (no ruling on Kyouichi's まったく)
- [x] **s122-0755** - もうッ、{pr06}もそんな風に… - Fujisaki says "Jeez". D39 only covers Komaki, but every other もう in this chapter (Komaki, Kyouko, Marie) is "Geez". - "Geez, {pr06}, you didn't have to say it like that!!" -- waived: D39 "Geez" is Komaki's もう only; taste

### s122-2
- [x] **s122-1413**: JP gist is ワタシは、アナタを…… (cut off, "you" as the object). The English names a feeling outright, which makes the confession a little more explicit than the JP. That is acceptable. Optional alternative if you want it closer to the JP: "I... you......". -- waived: optional (reviewer: acceptable)

### s144-1
- [x] s144-1057 / s144-1058 - そっか―――。 / ゴメン―――。 - the "--." pattern is still there in the middle of these lines ("I see--. Of course we are...", "Sorry--. I'll be going now..."), which doesn't match the D39 sync. - "I see-- Of course we are..." / "Sorry-- I'll be going now..." -- waived: owner ruling (mid-line "--.", see s006-0021)
- [x] s144-1334 - ずっと、あたしを…、この世界を護るヒーローでいてね。 - "Always be my... the hero who protects this world." reads as broken English, and the "me" that ties it to 1344 ("be my... no, not just mine") is lost. - "Always be the hero who protects me... who protects this world." -- waived: the break is the JP self-correction (あたしを…、この世界を), and "be my..." echoes 1344; taste
- [x] s144-0453 / 0966 / 1253 vs s144-1059 / 1401 - the place captions are spaced differently: "Shinjuku Ward--Central Park" vs "Shinjuku Ward -- Back Alley". - Use one form, e.g. "Shinjuku Ward -- Central Park". -- waived: D18/D33 (tight "X Ward--Y" where the spaced form is over 168 px, polish line 38)
- [x] s144-1045 / 1061 / 1149 / 1153 vs most of the file - "--" is sometimes written with no space before the next word ("do you--love me?"). Most lines use "-- " with a space. - Pick one spacing. -- waived: taste (no written dash-spacing rule)

### s144-2
- [x] s144-1577 - {pr34}―――。ありがとう… - this untouched line still has the "--." pattern mid-line ("{pr34}--. Thank you..."). D39 only covered line-final "--.", so the period after the name is now out of step with the sweep. Suggested EN: `{pr34}-- Thank you...` -- waived: owner ruling (mid-line "--.", see s006-0021)

### s146-s148
- [x] **s146-1085 / s146-1086 / s146-1089** (Doushin and Ryuuzan, 縁が―――、 / 因果の輪が―――、 / それでも―――、): a comma after the dash reads as a typo in English. -- waived: owner ruling ("--," for JP ―、, 36 lines; same class as mid-line "--.", see s006-0021)
- [x] **s146-1058** (Hakka elder, 永劫――――――、): same comma-after-dash problem. -- waived: owner ruling ("--,", see s146-1085)
- [x] **s146-0402 vs s148-0035 / s150-0176** (Genma's last words, {pn}―――、強く生きろ―――): the same line, recalled later, is spaced differently: "({pn}--stay strong--)" vs "{pn}-- stay strong--". This callback should look identical each time. -- waived: taste (no written dash-spacing rule; wording matches)

### s156-s164
- [x] s160-0776 / s160-0806 - 下賎の者が―――。 - unchanged lines still end "Base creatures--." (`--.`), which the D39 cleanup missed - "Base creatures-- Know your place." -- waived: owner ruling (mid-line "--.", see s006-0021)
- [x] s160-0196 / s160-0197 - お前も、さらりと… / マサキが無事だったんなら… - the Japanese tags these lines 御門 (Mikado), but they are clearly Murasame talking to Mikado. The English is written as Murasame. If the speaker tag shows in game, it's a native game error, not ours - no EN change. -- waived: speaker tag follows the JP data (native)
- [x] s160-0778 (narration) "Cosmo Red)" and s162-0183 (narration) "(untranslated)" - text fragments, probably dead data. Worth checking that neither can ever appear in game - no EN change if unused. -- waived: garbled-lines item (polish line 18)
- [x] s160-0153 / s160-0248 / s160-0421 - Red's へへへッ / ヘヘヘッ gives "Heh heh heh." twice but "Heh heh" at s160-0421. The count is uneven for the same kana; neither the Laughs table nor D39 (Kyouichi only) covers Red - s160-0421 "Heh heh heh, sorry, sorry." -- fixed: "Heh heh heh, sorry, sorry." (one spelling per character; with s082-0197)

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
- [x] s170-0698 (untouched line) - Assassin A ヘヘヘッ, followed straight away by Assassin B クックックッ - Both lines now read "Heh heh heh.", so two different laughs in the Japanese come out the same, back to back. The speaker tags are the only thing telling them apart. The Laughs table has no "anyone" row for ヘヘヘ; Kyouko's row uses "Hehehe". - Suggested EN: `Hehehe.` -- waived: both follow the table count (ククク = "Heh heh heh"; no ヘヘヘ row for anyone but Kyouko); taste

### s174-s178
- [x] It is accurate, and it keeps 生きられる, which the old "can be strong" dropped. -- waived: not a finding (positive note)
- [x] It answers s178-0369 ("It's true, people are weak") and leads into Maria's reply at s178-0371 ("Are you saying that's love?"). -- waived: not a finding (positive note)
- [x] Inugami still sounds terse and dry. -- waived: not a finding (positive note)
- [x] It also echoes Iwayama's 強くは生きられない at s178-0280 ("I can't live as strongly as you"). That echo is in the Japanese too, so this is a gain, not a problem. -- waived: not a finding (positive note)

### s180-s210
- [x] s210-0005 - 小蒔 「へへへッ、転校生クン、はじめまして。」 - The line uses the kana へへへ, not えへへ. Under the by-kana laugh ruling (D39), "Heh heh." reads like a smug boy's laugh rather than Komaki's bubbly one. - "Hehehe. Nice to meet you, Transfer-kun." -- waived: ruled (Komaki/Kyouko hiragana へへへ = "Heh heh", one spelling per character)
- [x] s210-0039 - 比良坂 「へへへ…。笑わないでね。」 - Same kana question. The line has "Ehehe", but the table gives Ehehe for えへへ only, so the laugh rows may not match the kana here. - Keep "Ehehe..." if that is the intended ruling for Hirasaka. Otherwise use "Hehehe... Please don't laugh." -- waived: owner ruling: Hirasaka's へへへ is "Ehehe" in both her lines (s032-0356), consistent per character but off the kana
- [x] s180-0189 / s180-0313 - 犬神 じゃあな gets two different renderings in the same script: "Later--" and "See you, Kurusu." Both fit Inugami's terse voice, so this is only noted, not flagged. -- waived: not a finding (noted only)
