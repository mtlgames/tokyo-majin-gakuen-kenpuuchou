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
- [x] **s002-1129** - 強くも生きられる生き物 (people are beings who can also live strong) - "too" could read as "like other people" rather than "as well as weak", and the 生きられる ("can live") nuance is gone. Suggested EN: "But give them something to protect, and they can live strong." -- fixed: "...and they can live strongly, too." (live back, も kept; echoes s178-0280; = s178-0370)
- [x] **s002-1467** (`>>*`, narration) - けだな (a fragment of the line "あとは、３階だけだな") - this looks like a split leftover. It repeats "...the 3rd floor." as narration right after 1465-1466. If it ever shows in game, a player sees a stray half-sentence. Suggested fix: check in game whether it displays. If it does, make it match its neighbour ("That just leaves the 3rd floor.") or blank it. -- waived: stray fragment, tracked by the garbled-lines item (polish line 18)
- [x] **s002-0060** - へへへッ (unnamed girl) - rendered "Hee hee!", while the same kana from Komaki is "Heh heh" elsewhere (0122, 0134). This is a cross-speaker spelling difference, not a break. -- fixed: "Heh heh!" (hiragana へへへ = house "Heh heh"; "Hee hee" is ふふ's)

### s004-s010
- [x] s008-0477 - イ・ヤ・だ。ボクも一緒にいるよ - The changed line works: it keeps the beat-by-beat refusal and sounds like Komaki. But it echoes her own s008-0343 イ・ヤ・だ・よ, which reads "No-way-no-how.", so the callback is spelled two ways. If the polish pass wants the echo to match, change s008-0343 to "No. Way. No how." or something close, and keep 0477 as it is. -- fixed: s008-0343 "No. Way. No how." (callback spelled one way)
- [x] s004-0050 - レスリング部の部長 - No problem. "Wrestling Club" now matches s006-0197, s006-0243 and the s006-0246 caption. -- waived: not a finding (positive note)

### s012-2
- [x] s012-1625 is the only NDS-written line in this part (narration `じゃあ、後で…` → "See you later..."). It matches Maria's s012-1623 wording exactly, and the s012-1626 PS1 line that follows reads on cleanly. -- waived: not a finding (positive note)
- [x] Inugami's warning at s012-0716 ("Make sure nothing but cherry blossoms gets scattered in Central Park...") is carried back correctly at s012-1472 and s012-1473. -- waived: not a finding (positive note)
- [x] Kyouichi's 妖刀 riddle (s012-1474 to 1476) keeps its setup and Komaki's "what's the answer?" reply. -- waived: not a finding (positive note)
- [x] Laughs follow the table: Maria's Fufufu/Ufufu, and Kekeke for the sword-wielding man. -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Kyouichi calls Maria "Maria-sensei", Kyouko calls Komaki "Sakurai-chan", Daigo stays firm, and Maria stays warm but formal. -- waived: not a finding (positive note)
- [x] The repeated runs (Daigo's reply branches, the second pass through the ambush) are alternate branches, not continuity breaks. -- waived: not a finding (positive note)

### s018-s020
- [x] s018-0555 - 雨紋 「おッ。あンた、いいコトいうねェ。」 (said to Misato) - Umon's "lady" is used for Amano (0416), and he uses "a lady" for women in general (0660). Using it here for Misato blurs who he is talking to and sounds odd for a fellow high-schooler. - "Oh? You said it." / "Oh? Nicely put." -- waived: taste; "lady" is Umon's address for women (0416, 0660)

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
- [x] s026-0198, s026-0233 - へへへッ (Kyouko) - The laugh table says Kyouko's ヘヘヘ is "Hehehe", and へ looks the same in hiragana and katakana. Both lines have "Heh heh", which is the spelling for ククク. - "Hehehe. Well, you know." / "Hehehe, maybe." -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s026-0970, s026-1019 - ただの虚けか――― (Shigure) - The line ends in a stray period after the cut-off dash: "fool--." - "Either you're a big-hearted man, or just a plain fool--" -- waived: D33 (JP ―――。 = "--.", polish line 45)

### s028-1
- [x] s028-1378 - 足掻きながらも、自分を―――いや、ましてや他人を (for all their struggling, [can't understand] themselves, no, still less others) - The sentence is clear in context, and dropping "can't understand" fixed the old version's double negative with 1379. The new problem is that "much less" comes before the negative it depends on, which only arrives in 1379 ("not something they can do"). On first read it is slightly awkward. Optional: keep 1378 and reword 1379 to "...perhaps they just can't." Or leave it, since the halting delivery suits Daigo's monologue. -- waived: optional (reviewer: the halting delivery suits the monologue)

### s028-2
- [x] s028-1604: 怪我の功名 plays on Misato's "don't get hurt" (怪我), and "lucky blunder" loses that pun. It's fine as it stands; an optional alternative is "Well, guess that's what you'd call a happy accident." -- waived: optional (reviewer: fine as it stands)

### s030-s036
- [x] s034-0532 - お前が創り出しただと？ (Daigo can't believe Shirou made it) - Shirou has just said "a new life-form I created", so "You created it?" reads as a flat repeat and loses the shock - "You *made* that thing?" -- waived: taste
- [x] s032-0576 - narration box holding only た。 (a stray fragment between "I'm sorry..." and "I'll... go home now.") - shows as "..." here. That's harmless, but someone should check whether the box actually appears in game. If the Japanese shows it too, it's native. - keep "..." or suppress the box. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s030-0135: archaic Kidoushuu threat. -- waived: not a finding (positive note)
- [x] s032-0158: Kyouichi's laugh cut off. -- waived: not a finding (positive note)
- [x] s032-0262: Maria flustered. -- waived: not a finding (positive note)
- [x] s032-0435: the Dr. Faust letter, which sets up "I envy your <Power>". -- waived: not a finding (positive note)
- [x] The nurse lines (s032-0526, 0561/0562, 0591/0592) lead straight into the PS1 "and save someone's life." -- waived: not a finding (positive note)
- [x] s034-0001: the claps lead into "Splendid--". -- waived: not a finding (positive note)
- [x] s034-0488: Daigo's hum callback. -- waived: not a finding (positive note)
- [x] s034-0529–0531: <Vessel> matches the earlier s034-0291. -- waived: not a finding (positive note)
- [x] s036-0074 and 0086/0087: Komaki's plea; she calls her "Hirasaka-san", as she does elsewhere. -- waived: not a finding (positive note)
- [x] s036-0089 and 0126: Daigo. -- waived: not a finding (positive note)

### s038-1
- [x] **s038-1377** - JP: a strained laugh to save face after Kyouichi forgets him - problem: "hee hee" reads giggly for Kisaragi, whom the style reference calls "calm, curt, precise"; the table has no Kisaragi row. Mizuki and Mikado have their own "Heh heh" rows. - suggested EN: no line change, since the table binds. The controller could ask the user about a Kisaragi row (ふふ(ふ) = "Heh heh"), which would make this line "Heh... heh heh..." (what it said before). -- waived: the table binds; a Kisaragi row in the shared Laughs table is an owner/cross-repo call

### s038-2
- [x] s038-1613 - 杏子 `へへへ…` (Kyouko caught selling the paper twice) - the Laughs table gives Kyouko's ヘヘヘ as "Hehehe", but this line has "Heh heh...", which reads like Kyouichi's laugh - `Hehehe...` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s038-1686 - 杏子 `へへへッ` (Kyouko teasing before her reveal) - same laugh spelling problem - `Hehehe.` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)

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
- [x] **s044-0220** (あはははははは, 6 は): "ahahahahahaha" has 6 "ha", so it follows the "count kept" rule in the Laughs table. It is lowercase after "Uh...", as the mid-sentence rule asks. Maria's next line (0221, "Laughing it off won't work.") still follows on. -- waived: not a finding (positive note)
- [x] **s044-0335** (お前ら): "you lot" now carries the plural, so the line speaks to both Kyouichi and the hero. It suits Inugami's gruff, dry voice. 0337 "That goes for you too, {pr29}..." repeats the point slightly, but the Japanese does the same (お前ら…{pr29}も), so it stays. -- waived: not a finding (positive note)

### s046-s048
- [x] s048-0001 - ウオオオオッ――― - "Uooooh--." has a full stop after the dash. The other cut-off lines just end on "--". - `Uooooh--` -- waived: D33 (JP ―――。 = "--.")

### s050
- [x] s050-0631/0632: Yukino says she has to change, then that she has to sweep the shrine grounds. Two "I've gotta" lines in a row read choppy, and "too" has nothing to attach to. Suggested EN: -- waived: taste (0632 ruled in line review, polish line 10)
- [x] s050-0634: Kyouichi calls Yukino a restless one (慌しい奴). "Always in such a rush" doesn't fit, because he met her a few hours ago. Suggested EN: "Geez, what a restless girl." -- waived: ruled in line review (polish line 10: "Geez, she's always in such a rush.")
- [x] s050-0618: Yukino stammers out "s-so, see you later" (じッ、じゃッ). "R-Right" reads like she's agreeing with someone; the stammer should show her running off. Suggested EN: "S-So, see ya later!" -- waived: taste ("R-Right" stammer reads as her leaving)
- [x] 0610–0611 lead straight into 0612's "Only--". -- waived: not a finding (positive note)
- [x] 0617–0620: Yukino slips out to avoid the "heavy talk". Kyouichi says "heavy talk" again at 0853. -- waived: not a finding (positive note)
- [x] 0625–0630: Yukino's rough voice and her "Hina" / "Nee-sama" exchange with Hinano stay consistent. -- waived: not a finding (positive note)
- [x] 0710–0715: Komaki's broom gag pays off the sweeping excuse, and Kyouichi's "you were listening in?" lands. -- waived: not a finding (positive note)
- [x] 0676–0680: 0679 (PS1) slots into the middle of the new feng shui sentence without a seam. "Geomancy" matches Ryuuzan's 1077, and Kyouichi's "just fortune-telling" still follows. -- waived: not a finding (positive note)
- [x] 1101, 1150–1151 and 1179 read on into the PS1 lines around them. Ryuuzan's voice stays measured and archaic. -- waived: not a finding (positive note)
- [x] 1342 matches Daigo's 1341 and 1355. -- waived: not a finding (positive note)

### s052-s054
- [x] **s054-0625** (Kyouichi; JP 俺だって、そうおもいてェさ): OK. It follows s054-0622 ("So to him, we were never really his friends...") and the hero's reply between the two lines. "I wanna believe we were, too." is clearer than the old "that too". The voice is still Kyouichi: casual, with "wanna". -- waived: not a finding (positive note)
- [x] **s054-1326** (Misato; JP 弱音を吐いて): OK. "for sounding so weak" fits the JP better than "being so weak", since she is apologising for voicing fear, not for being weak. It still reads on from s054-1324 "I'm sorry...", and her voice stays soft and polite. -- waived: not a finding (positive note)
- [x] **s054-1377** (Gankaku; JP 捜しでいる): OK, and an actual fix. "someone" now sets up s054-1379 "A certain woman--". The old "something" didn't. The broken grammar ("We... is") matches his other lines ("Me... was ordered", "If me tells you"). -- waived: not a finding (positive note)

### s056-s064
- [x] s060-0245 / s062-0141 / s062-0146 - もうッ / しょーがないなァ (Komaki) - Komaki's exclamation is spelled "Geez" in s060-0245, "Jeez" in s062-0141 and "Jeez!" in s062-0146. Kyouko also says "Geez". - Use one spelling: "Geez, you're hopeless." / "Geez! Why'd you go and scare her!!" -- waived: Jeez/Geez same word, mixed game-wide; taste
- [x] s062-0395 - 屋上で待っているぞ、餓鬼共… (Raikaku) - "up top" is casual for archaic villain speech. - "I shall await you on the roof, brats..." -- waived: taste (屋上《うえ》: the ruby reading is followed)

### s066-s068
- [x] **s068-0072** (小蒔 「そうだよね…。」): "Yeah, that's right..." works. Komaki is answering Daigo's "We won't leave you or Misato alone" (0070) after her "O-Okay." (0071), and the line runs on into "I'm sure we'll be fine!" (0073). It fits her style-reference voice and the beat of her trying to sound braver than she feels. -- waived: not a finding (positive note)
- [x] **s068-0494** (岩山 「…ひひ。」): "hee hee" follows glossary ruling D38 (ひひ = Hee hee, two ひ so two hees). The joke still works: Kyouichi panics in 0495 and Komaki's "Pfft!" lands in 0496. It also matches the style reference, where Iwayama "flirts with boys". -- waived: not a finding (positive note)

### s070-s072
- [x] s070-0008 - 醍醐 ああ――― - "Yeah--." has a stray period after the `--` held beat; other `--` lines end bare - "Yeah--" -- waived: D33 (JP ―――。 = "--.")
- [x] s072-0063 - 京一 {pr00}――― - same stray period - "{pr00}--" -- waived: D33 (JP ―――。 = "--.")

### s074-1
- [x] **s074-1510** (そんなの…間違ってるよ): the new line "What you're doing... is just wrong." works. It comes straight after Fujisaki's "Am I right?". The old "That's... just wrong." could be read as Komaki saying the names were guessed wrong. The new wording makes it a moral objection, and it leads cleanly into 1511 ("You're... trampling on Aoi's kind heart..."). It still sounds like Komaki: blunt and emotional. -- waived: not a finding (positive note)
- [x] **s074-1546** (レディが助けを求めてンだ): the new line "A lady's calling for help." works. The style reference says no phonetic spelling, and Umon's other lines don't clip "-ing" either (s016-1131: "If we don't save her quick, that lady's in trouble."). His casual tone comes through the contraction and "lend a hand!!" in 1547. -- waived: not a finding (positive note)

### s074-2
- [x] s074-1583 - 美里 ]月日が流れるのが、あっというまだったわ… - This `>>*` narration copy of s074-1580 is worded differently ("The time went by in the blink of an eye..." vs "The months just flew by..."). The same Japanese line now reads two ways. - Suggested EN: `Misato ]The months just flew by...` -- waived: stray `>>*` copy (the "Misato ]" prefix is junk data), garbled-lines item (polish line 18)

### s076-s078
- [x] s076-0677 - 負け犬呼ばわりされたくない (no one wants to be called a loser) - "us" puts Kyouko among the people Kyouichi called losers, but he only called Daigo and the hero that. It reads fine as her taking Daigo's side, so this is optional - "Who'd want some stray dog calling them a loser, right?" -- waived: optional (reads as Kyouko taking Daigo's side)

### s080-1
- [x] s160-0720 (in a different chapter file, noted for the D43/polish sync): 正義の祈りが、我を呼ぶッ - the same Ranger catchphrase is "the prayers of justice call us," there, but "call us forth" in s080-0861, s080-1244 and s086-0384. The running catchphrase should match: "the prayers of justice call us forth," -- fixed: "the prayers of justice call us forth,"

### s080-2
- [x] s080-1510 (the only `>>*` line) - JP is a stray narration piece, `　　　　戻ってきたみたいだしねッ。` ("…looks like they've come back!"). It is a leftover copy of the end of s080-1433, and the block after it (1511+) repeats the staff-room scene, so the player probably never sees it. - The English adds "besides," which is not in this piece: それに is in s080-1432, already translated as "And------". It also starts with a lowercase letter, and its wording doesn't match the line it copies ("looks like the other two are back too!"). If it ever showed, it would read as a broken sentence. - Suggested EN: `looks like they've come back!` (or the s080-1433 wording, if the extra words fit). -- waived: ruled in line review (polish line 13); stray tail, none shows in game (polish line 18)
- [x] Kyouko 1413–1426 carries on from s080-1 (the "Miss Kyouko Tohno" sentence is split across two lines and still reads on). Her voice stays sassy. -- waived: not a finding (positive note)
- [x] Inugami's branch replies stay dry and gruff: "Hmph", "you lot", "greenhorns". -- waived: not a finding (positive note)
- [x] Maria: "Fufufu" in every line, follows D25. The センセイ line becomes "I". -- waived: not a finding (positive note)
- [x] Misato: "Hee hee" for うふふ, follows the laugh table. -- waived: not a finding (positive note)
- [x] Kyouichi and Daigo stay in their usual voices. -- waived: not a finding (positive note)
- [x] No continuity breaks between branches and no late reveals given away. -- waived: not a finding (positive note)

### s082-s084
- [x] s082-0142 - 龍……！？ (Daigo puts together 竹林 + 龍 and gets Ryuuzan's place) - Adding "Ryuu" is a good fix for English players, since it sets up Komaki's "Grandpa Ryuuzan!!" in the next line. But the quoted romaji after "A dragon..." is a little clunky. - `Dragon... Ryuu...!?` -- waived: taste (added last round)
- [x] s082-0004 Akai "Ah...": reads as stunned and leads well into Kurosaki's "Y-Yeah...". -- waived: not a finding (positive note)
- [x] s082-0182: "Kozunu clan's grudge, carried for over a hundred years" follows on from 0181's "deep-rooted grudge" with no break. -- waived: not a finding (positive note)
- [x] s084-0022 "And remember this--": joins 0021 to 0023-24 ("light and shadow were born from the same place") cleanly. -- waived: not a finding (positive note)
- [x] Kozunu's mix of rough lines (てめェ → "Yeah", "Don't you forget this") and formal ones ("I shall devour") matches the Japanese throughout. -- waived: not a finding (positive note)
- [x] His death scene keeps its full weight: the moon, "Protect this woman", "So long". -- waived: not a finding (positive note)
- [x] Komaki's anger, Misato's grief and Ryuuzan's closing lines are as strong as the Japanese. -- waived: not a finding (positive note)
- [x] The Cosmo Rangers are hammy and consistent; the "We'll show you, she says" joke still lands. -- waived: not a finding (positive note)
- [x] The repeated and branching lines (0040-0045 vs 0092-0093, Komaki's 0119-0124) are alternative replies, so they don't break continuity. -- waived: not a finding (positive note)
- [x] Nothing gives the later Yagyuu reveal away: "SOMEONE turned him" stays vague. -- waived: not a finding (positive note)

### s086-1
- [x] **s086-0120, 0879, 1220** (美里 えェ… → "Yes..."): each one agrees with the line before it. At 0120 she agrees with Komaki's "I'd like to tell her that!". At 0879 she answers Kirishima's "all of you have <Power>?". At 1220 the line follows 1217's "Yes... I'm so glad". "Yes" fits better than the old "Well...", and her voice stays soft. -- waived: not a finding (positive note)
- [x] **s086-0663** (小蒔 キミのバカさ加減に呆れてんだよ → "He's just appalled at how dumb you are."): Kyouichi asks the hero "Stomach hurt from nerves?" and Komaki answers for the silent hero, using キミ for Kyouichi. The old "I'm" gave the wrong sense, so this is fixed. The 0664 "What!?" still follows. -- waived: not a finding (positive note)
- [x] **s086-1026** (美里 行ってしまったわね… → "They're gone..."): reads on into 1027 "I wonder if those two will be all right...". Fine. -- waived: not a finding (positive note)
- [x] **s086-1245** (岩山 ひひ → "hee hee"): matches D38 (ひひ = Hee hee), lowercase because it is mid-sentence. Iwayama's flirting with boys stays in. -- waived: not a finding (positive note)
- [x] **s086-1317** (高見沢 は～いッ！！ → "Oka~y!!"): keeps Takamizawa's "~" and her childish bubbliness. It differs from Komaki's はーい "Okaaay!" at 0285, which is right since the two kana differ. -- waived: not a finding (positive note)

### s086-2
- [x] s086-1462 / s086-1463 - 我の邪魔を… / 我の邪魔をするものはあァァ… (the spirit repeats itself and draws the second one out) - the JP repeats the same phrase, but the EN uses two different verbs ("hinder" / "stand in my way"), so the echo is lost. - `Those who get in my way...` / `Those who get in my waaay...` -- waived: taste
- [x] s086-1532 / s086-1613 and s086-1534 / s086-1615 - あの方の創る獣の王国 / あの方の王国 (あの方 is a reverent "that one") - "that person" sounds flat and clinical for a possessed man in awe of his master. Without giving the master's identity away: - `The kingdom of beasts that one will create------` / `that one's kingdom--` -- waived: あの方 is plain (no emphasis dots); the s062 "MASTER" ruling covers あ・の・お・方 only
- [x] s086-1540 / s086-1621 - それより今は、彼女を探すのが先――― - "More importantly, right now finding her comes first--" is clunky. - `Anyway, finding her comes first right now--` -- waived: taste
- [x] s086-1520 / s086-1563 - きゃあッ / きゃッ (少女の声 / 少女, both Sayaka) - the same voice gets "Eeek!!" in one place and "Kyah!!" in another; the file uses "Kyah!!" elsewhere (s086-1451). - `Kyaah!!` at s086-1520 -- waived: different kana (きゃあ vs きゃ); 1563 fixed to "Kyah!!" last round
- [x] The repeated blocks (s086-1603–1680 repeat s086-1522–1599) and the jumps at s086-1449→1450 and s086-1489–1492 are other branches or replies. -- waived: not a finding (positive note)
- [x] "Ves... sel...?" at s086-1465 says what ウツワ says and adds nothing. -- waived: not a finding (positive note)
- [x] Voices hold all through: -- waived: not a finding (positive note)
- [x] Split sentences stay split in order: s086-1524/1525, 1553/1554, 1533/1534. -- waived: not a finding (positive note)

### s092-2
- [x] s092-1387 - せいぜい無様に逃げ回ることだな ("you'd best run around pathetically") - reads fine, but drops the sneer in せいぜい ("you'd best") - optional: "If you don't want to get eaten, you'd best run around like the pathetic fools you are!!" -- waived: optional (fixed "want to" last round)
- [x] The two new NDS lines (>>* 1385 and 1387) fit with the PS1 lines around them (1380, 1381, 1384, 1386). The 男の声 villain sounds crude and taunting throughout. -- waived: not a finding (positive note)
- [x] 1395–1400 repeat, but they are alternative branches, so not a continuity break. -- waived: not a finding (positive note)
- [x] Amano's laughs follow the Laughs table: 1410 ふふふ = Hee hee, 1412 ふふふふ = Hee hee hee, and in the previous part 1369 フフフ = Hee hee hee. -- waived: not a finding (positive note)
- [x] 1389 uses the glossary term "possessor" for 憑依師. -- waived: not a finding (positive note)
- [x] Amano's lofty "end of the century" speech (1401–1406) is meant to sound out of character because she is possessed. Kyouichi's and Komaki's replies at 1407–1409 call that out. -- waived: not a finding (positive note)
- [x] Voices hold all part long: Kyouichi stays slangy, Daigo calm, Komaki says "Amano-san", and Kirishima's "Y-Yes!!" keeps the stammer. -- waived: not a finding (positive note)

### s094-s096
- [x] **s094-0776**: JP gist: a narration fragment し、 ("and,"). Problem: this NDS-new line stands alone between Kyouichi's 0775 and a repeat of the same line at 0777, so if it is ever shown the player sees a bare "and,". It is probably a leftover piece of a split branch line. Suggested EN: check in game whether it is ever displayed. If it is, attach it to the line it belongs to; if it never shows, leave it. -- waived: stray fragment, tracked by the garbled-lines item (polish line 18)

### s104
- [x] s104-1004 (`>>*`) - (narration) 「、あたし～、そろそろ行くわね～。」 - Not changed since the last review. The speaker tag is narration, but the words are Urami's, and the Japanese opens with a stray comma. The English repeats 1002 (probably another branch). Check in game that the box doesn't show Urami's line with no name. - keep `I'll~ be going now~` -- waived: stray fragment, tracked by the garbled-lines item (in-game check)
- [x] s104-0367..0373 - 裏密 Onmyoudou lecture - Over 7 boxes the English sentence gets lost: "taking all things in creation~," never gets its verb. It's a PS1 line and it does sound like Urami rambling, so no story break. - optional: `Onmyoudou is~... for all things in creation~,` -- waived: optional (reviewer: no story break)

### s106-1
- [x] s106-0589 - 天変を引き起こす魔星 - "a demon star" is lowercase, but glossary.md line 662 says Demon Star is always capitalised (0586 and 0590 are capitalised) - "In Onmyoudou, it is seen as a Demon Star that brings upheaval in the heavens." -- fixed: "a Demon Star"

### s108-s110
- [x] s110-0908 - 田中 ははは - Written spaced as "Ha ha ha". The glossary's Laughs table spaces はは only for Higa and Liu, and Tanaka is in neither row. - "Hahaha, is there really someone like that?" -- fixed: "Hahaha, ..." (joined; the only spaced はは outside Higa/Liu)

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
- [x] s116-0019 / s116-0093: the two hospital captions (桜ヶ丘中央病院―――病室 / ―――ロビ―) are formatted differently: "Sakuragaoka -- Sickroom" vs "Sakuragaoka Hospital Lobby". Suggested EN for 0019: "Sakuragaoka Hospital -- Sickroom". Alternative for 0093: "Sakuragaoka -- Lobby". Either way, use one pattern. -- waived: D18 (caption box 168 px; "Sakuragaoka Hospital -- Sickroom" is longer than s032-0001's 192 px form; each caption shortened to fit)

### s118-1
- [x] **s118-0233, 0656, 0679, 0739, 0759, 0816, 0834, 1137**: `{prNN}------.` / `{pr26}--.` - stray period after the cut-off dash. The other route endings (0106, 0152, 0221, 0244...) have no period. Suggested EN: `{prNN}------` / `{pr26}--`. -- waived: D33 (JP ――――――。 = "------."); the bare ones (0106, 0152...) also end ―。 in the JP: game-wide 1654 bare vs 195 "--." lines for JP ―。, owner call

### s118-2
- [x] s118-1656, s118-1657 (`>>*`, narration) - JP is leftover tails of other lines: 「ぞ、{pr02}！！」 is the end of 1655 and 「挨拶にいかんとなァ」 is the end of 1576 - the EN copies the tails ("go, {pr02}!!" / "have to go pay my respects."). They sit between Daigo's "Let's go" and a repeated block, so they're probably never shown. If they can be shown, a narration box with half a sentence reads as broken. Suggested: check whether they can show; if they can, use the full lines ("Let's go, {pr02}!!" / "I ought to bring them some fine sake when I pay my respects.") or keep them as they are if they're dead data. -- waived: stray fragments, same class as the garbled-lines item (polish line 18)
- [x] s118-1565 - 美里もいうようになったな (Kyouichi speaking to Misato) - the third person "Misato's learned…" feels slightly off when he says it to her face. Suggested: "Heh heh, you've learned to talk back, Misato." -- waived: faithful (the JP is third person too)
- [x] s118-1637 / s118-1718 - Rikudou's フフフ is rendered "Hee hee" per the "others" row of the Laughs table. It's correct under the ruling but soft in the middle of a menacing speech. No change unless the controller wants a Rikudou row (e.g. "Heh heh heh", the same as her ククク). -- waived: D36 (characters other than Maria keep their own laugh)

### s120
- [x] s120-0112/0120/0126/0140 - Komaki's へへへ(ッ) - rendered "Heh heh (heh)". The laughs table only covers えへへ (Ehehe) and Kyouko's ヘヘヘ (Hehehe), so plain へへへ for Komaki has no rule. This is a consistency question for the polish pass, not a break - suggested EN: keep it, or rule a spelling for へへへ in the glossary. -- waived: kept (Komaki へへへ = "Heh heh" game-wide); table row is an owner/cross-repo call (as s022-0112)

### s122-1
- [x] s122-0111 - 何処かに眠る龍命の塔 - "asleep somewhere below" adds "below", which isn't in the JP; 0177 only later says the tower works underground - "the Tower of Ryuumei, asleep somewhere--". -- fixed: "asleep somewhere--"
- [x] s122-0068 - caption 桜ヶ丘中央病院―――病室前 - "Sakuragaoka -- Sickroom Door" doesn't match the other hospital captions (0018 "Sakuragaoka Central Hospital", 0077 "Sakuragaoka Hospital Lobby") - "Sakuragaoka Hospital -- Sickroom". -- waived: D18 (as s116-0019: the suggested form is over 168 px)
- [x] s122-0995 - 美里 そうね… agreeing with Komaki's hope - "Well..." sounds hesitant - "Yes..." (0783 "Well..." is a reply to a question, so it's fine). -- fixed: "Yes..." (assent ruling, polish line 36)

### s122-2
- [x] **s122-1413**: JP gist is ワタシは、アナタを…… (cut off, "you" as the object). The English names a feeling outright, which makes the confession a little more explicit than the JP. That is acceptable. Optional alternative if you want it closer to the JP: "I... you......". -- waived: optional (reviewer: acceptable)

### s138-s142
- [x] s140-0036, s140-0078, s140-0088, s140-0109 - JP ends in ―――。 - the EN keeps a full stop after the dash ("Only human, after all--.", "That woman's eyes--."), which looks odd beside the plain "--" everywhere else in the chapter - drop the full stop: "Only human, after all--", "That woman's eyes--", "easily broken--", "watching over this Tokyo--". -- waived: D33 (JP ―――。 = "--."; mixed use game-wide noted under s118-0233)
- [x] s138-0092, s142-0079 - 小蒔 へへへッ - "Heh heh." The Laughs table has no へへへ entry for Komaki (only えへへ = Ehehe). Not wrong, but worth a ruling for consistency - keep "Heh heh" or add a row to the table. -- waived: kept "Heh heh" (as s022-0112); table row is an owner/cross-repo call

### s144-2
- [x] s144-1561 - 実際、その通りなんだから - "It's exactly right, after all." is a little stiff after Amano's teasing - suggested EN: "Because it's true, after all." -- waived: taste

### s154
- [x] **s154-1463** - stray fragment `､ぜ、{pr00}。` (narration, `>>*`) - shows "go, {pr00}." as a broken half-line if it can ever be reached. It's likely leftover junk in the JP data. Check whether it can be reached. If it can't, leave it; if it can, blank it or match it to 1462: "Let's go, {pr00}." -- waived: stray fragment, tracked by the garbled-lines item (polish line 18)
- [x] **s154-0107** - 女生徒 (Komaki before her name tag) へへへ―――ッ - "Heh heh heh--". Komaki's へへへッ is "Heh heh" everywhere else in the chapter. Not a break, just a small inconsistency. Suggest "Heh heh--". -- waived: same line as s002-0111 / s120-0112 (all "Heh heh heh--", tagged 女生徒); follows the Komaki へへへ owner call (s022-0112)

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
- [x] s170-0699 / 0715 / 0722 - 暗殺者Ｂ クックックッ - "Ku ku ku" isn't in the Laughs table; its nearest row is ククク = Heh heh heh. - "Heh heh heh." -- fixed: "Heh heh heh." / "Heh heh heh..." (as the other ~55 クックック lines)
- [x] s170-0745 - (narration) でも / 思ってるのか？ - "...you think?" is a stray fragment between the two copies of 0740-0744. It's probably a branch or engine leftover, but check that it doesn't show in game as an orphan box. - leave it, or make it match 0740 if it does show. -- waived: stray fragment, tracked by the garbled-lines item (polish line 18)
- [x] s170-0145-0151 - 弟 ×5 - "my brother" appears 5 times in 7 lines. That's acceptable since it was a deliberate change; this is just a note for the polish pass. - no change needed. -- waived: not a finding (reviewer: no change needed)

### s174-s178
- [x] s178-0370: JP 護るべきものがあれば、強くも生きられる. The new EN drops "live", which loosens the echo of Iwayama's s178-0280 "I can't live as strongly as you" (強くは生きられない). Optional suggested EN: "But give them something to protect, and they can live strong, too." -- fixed: "...and they can live strongly, too." (= s002-1129)
- [x] s174-0065 (untouched line): Kyouko's へへへッ is "Heh heh." here, but her ヘヘヘッ at s174-0156 is "Hehehe" (glossary Laughs table: Kyouko ヘヘヘ = Hehehe). The glossary lists only the katakana form, so this is a consistency nit. Suggested EN: "Hehehe. Hiya!" -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s178-0254: the new "I... What I feel for you......" reads on from s178-0253 "I--". The confession is still cut off before it lands, and the scene cut to Inugami and Iwayama holds. -- waived: not a finding (positive note)
- [x] s178-0305: "watching so many die--" flows into s178-0306 "that's the fate of a man with endless life...". It stays terse, in Inugami's voice, and doesn't give anything away early: s178-0306 already states his endless life. -- waived: not a finding (positive note)
- [x] s178-0370: it follows "...It's true, people are weak." and sets up Maria's "Are you saying that's love?" cleanly. -- waived: not a finding (positive note)
