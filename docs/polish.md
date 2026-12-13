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
- [x] s002-1467 - (narration) けだな。 is the leftover tail of あとは、３階だけだな - "...the 3rd floor." has no speaker and sits between two "Let's go, {pr00}." lines. If a player ever sees it, it reads as a stutter right after s002-1465 "That just leaves the 3rd floor." The Japanese is just as broken, so this is probably dead text, and `docs/polish.md` already tracks it. Still needs a warp `--at` check to confirm it never shows. If it does show, suggested EN: copy s002-1465 in full ("That just leaves the 3rd floor."). -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **Voices** match the style reference throughout: -- waived: not a finding (positive note)
- [x] **Laughs** follow the glossary. -- waived: not a finding (positive note)
- [x] **Continuity:** -- waived: not a finding (positive note)
- [x] **Late reveals** stay hidden: -- waived: not a finding (positive note)
- [x] **Running gags land:** Kyouichi fleeing Anko, the price list, "Don't 'gah, Anko' me!", "You IDIOOOOT!!" -- waived: not a finding (positive note)

### s004-s010
- [x] s008-0463 - 杏子 「へへへッ。無事で良かった」 - The laugh table lists Kyouko's ヘヘヘ as "Hehehe", but this line uses "Heh heh". The table only covers katakana, so this is a ruling question. Suggested EN: "Hehehe. I'm glad you're safe." -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)

### s012-1
- [x] **s012-0575, 1149, 1155, 1202**: Kyouko's laugh へへへッ / へへへへッ is "Heh heh." / "Heh heh heh." The Laughs table in glossary.md has Kyouko ヘヘヘ = "Hehehe", but those lines are hiragana へへへ. If the ruling covers hiragana too, make them "Hehehe" (and "Hehehehe" for 1202). -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] **s012-0642, 0672, 1246** (outside the brief, for the controller): these English lines contain hard line breaks. 0642 is split into 4 rows and 1246 into 3, but the box holds 2. Worth checking that the build re-wraps them. -- waived: D17 pages (explicit rows page in twos); validate ok

### s012-2
- [x] s012-1625 is the only NDS-written line in this part (narration `じゃあ、後で…` → "See you later..."). It matches Maria's s012-1623 wording exactly, and the s012-1626 PS1 line that follows reads on cleanly. -- waived: not a finding (positive note)
- [x] Inugami's warning at s012-0716 ("Make sure nothing but cherry blossoms gets scattered in Central Park...") is carried back correctly at s012-1472 and s012-1473. -- waived: not a finding (positive note)
- [x] Kyouichi's 妖刀 riddle (s012-1474 to 1476) keeps its setup and Komaki's "what's the answer?" reply. -- waived: not a finding (positive note)
- [x] Laughs follow the table: Maria's Fufufu/Ufufu, and Kekeke for the sword-wielding man. -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Kyouichi calls Maria "Maria-sensei", Kyouko calls Komaki "Sakurai-chan", Daigo stays firm, and Maria stays warm but formal. -- waived: not a finding (positive note)
- [x] The repeated runs (Daigo's reply branches, the second pass through the ambush) are alternate branches, not continuity breaks. -- waived: not a finding (positive note)

### s014-s016
- [x] s014-0088 and s016-1153 (`>>*`, narration): garbled stray fragments (`ｵゃ` / `ｽし`) inside repeated branch blocks. Waived as "stray fragment, tracked by the garbled-lines item" (polish lines 103-104). -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s016-0933: Kyouko's へへへッ is "Heh heh". Waived because the hiragana form is the house "Heh heh" (polish line 106). -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s016-0459: {pr02} appears twice in one line. Waived because name tokens must match the JP (polish line 107). -- waived: name tokens must match the JP (as polish line 49)
- [x] s016-0692 (Kyouichi, "Hatching a plan to destroy the world or something?"): reads straight on from 0691 "Urami and Inugami-- what a combination." Inugami's "I can hear you, Houraiji." lands as a reply to it. The voice fits Kyouichi's teasing. -- waived: not a finding (positive note)
- [x] s016-0968 (Kyouichi, "Misato's not a kid anymore."): sits cleanly between "Come on, {pr00}, what's the harm?" and "Besides--". It's in his voice and the argument flows. -- waived: not a finding (positive note)
- [x] The chestnut-haired girl (Sayo) gives away nothing early. -- waived: not a finding (positive note)
- [x] Raito Umon's intro matches his style-reference row (casual, "the great"). -- waived: not a finding (positive note)
- [x] Callbacks hold: Urami's "beast and bird / direction of the Sheep" omen appears in both the Inugami branch and the Kyouko branch, and Daigo reads it again in Shibuya. -- waived: not a finding (positive note)
- [x] Comedy beats land: "A total... sweetheart", "We are most pleased!", the "pretty nee-chan" gag repeats. -- waived: not a finding (positive note)
- [x] Maria's laughs (Fufufu), Daigo's "Hmph"/"Mm", and Komaki's ボク energy are consistent. -- waived: not a finding (positive note)
- [x] The ramen-invite permutations are branches, and they stay internally consistent: who pays, and who refuses and why. -- waived: not a finding (positive note)

### s018-s020
- [x] s018-0555 - 雨紋 「おッ。あンた、いいコトいうねェ。」 (said to Misato) - Umon's "lady" is used for Amano (0416), and he uses "a lady" for women in general (0660). Using it here for Misato blurs who he is talking to and sounds odd for a fellow high-schooler. - "Oh? You said it." / "Oh? Nicely put." -- waived: taste; "lady" is Umon's address for women (0416, 0660)

### s022-1
- [x] s022-0661 / s022-0667 (`>>*`) - いまいち的を射んな (Daigo can't follow Kyouichi's vague warnings) - **Still unfixed from the earlier review.** "That doesn't quite hit the mark" still reads as Daigo calling Kyouichi wrong, and it comes oddly after "Girls don't interest that thing." - `Hmm. I'm still not following you.` -- waived: ruled in line review (polish line 6: doubt, "doesn't quite hit the mark")
- [x] s022-0112 / s022-0236 - 小蒔「へへへッ」 - Komaki's へへへッ is "Heh heh", but Kyouichi's identical へへへッ (0257, 1246) is "Heh heh heh". The laughs table doesn't rule on へへへ for Komaki, so the count is inconsistent within the chapter - `Heh heh heh` (or add a ruling to the laughs table). -- waived: Komaki's hiragana へへへ = house "Heh heh" (fixed so last round)
- [x] 0643: now "The Director?" -- waived: not a finding (already fixed)
- [x] 0712: now "huge voice" -- waived: not a finding (already fixed)
- [x] 1205 / 1206: no longer repeats "the Director" -- waived: not a finding (already fixed)
- [x] 1305: now "Take good care of me~!!" -- waived: not a finding (already fixed)
- [x] 1387: now "Uh-huh..." -- waived: not a finding (already fixed)
- [x] **Callbacks kept:** -- waived: not a finding (positive note)
- [x] **Branches:** the Urami/Inugami branches stay consistent (student vs teacher at 0840 / 0849). Arisa and Reiji are named only where the Japanese names them. -- waived: not a finding (positive note)
- [x] **`>>*` lines** (0593, 0594, 0661, 0667, 0691, 0703, 0708, 0713, 0719, 0912, 1031): all read on from the lines around them. Same voices and names. -- waived: not a finding (positive note)
- [x] **Laughs** match the table, e.g. Fujisaki's フフフッ = "Hee hee" and フフフフ = "Hee hee hee". -- waived: not a finding (positive note)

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
- [x] s028-0874 / 1051 / 1235 (also s074-0970) - 出所してきてたのか, "so he's been released after all" - "juvie" is slang, a little loose for steady Daigo. The flashback (1337-1342) hasn't yet shown that Magatsu was a juvenile offender, so the word says it early. Not a real reveal, since 出所 already says he was locked up. - "So... he's out after all." or "So... they've let him out after all." -- waived: "juvie" ruled in the story pass (polish line 43; s074-0970 matched to it)
- [x] s028-0420 - 見習い看護師でェ～ - Kyouko's fake-nurse act spells its drawn-out sounds two ways. Lines 0411 and 0420 use "~" ("I'm~ a trainee nurse~,"), while 0415, 0419 and 0440 stretch the vowels ("emergencyyy", "abouuut", "theeen"). Pick one for the gag. - "I'm a traaainee nurse, and..." -- waived: taste (the JP stretches with ～ throughout; both spellings carry the act)
- [x] 0456 reads on into 0457. -- waived: not a finding (positive note)
- [x] 0526 reads on into 0527 ("...threw me out the window"). -- waived: not a finding (positive note)
- [x] 0547 leads into 0548. -- waived: not a finding (positive note)
- [x] 0914 uses "she" for Komaki, which matches the context. -- waived: not a finding (positive note)
- [x] 1124's whispered aside gets Fujisaki's teasing voice. -- waived: not a finding (positive note)
- [x] 1313 and 1326 fit the flashback's run-on sentences. -- waived: not a finding (positive note)
- [x] 1578 keeps Daigo's fury ("you bastard"). -- waived: not a finding (positive note)
- [x] The tattoo setup (0257) pays off at 0792/0793 and 0935. -- waived: not a finding (positive note)
- [x] The 0275-0283 dream matches the 1380-1388 flashback word for word. -- waived: not a finding (positive note)
- [x] The "Commander" joke and the shop-greeting gag (0411 lines up with 0440/0441) both land. -- waived: not a finding (positive note)
- [x] Magatsu ends crude and menacing. -- waived: not a finding (positive note)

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
- [x] **s038-0962**: 裏密 「うふふふふ～。」 has five ふ but the EN gives three hees ("Hee hee hee~"). At 0965 and 0972, six ふ give five hees. The Laughs table says one hee per ふ after three. Suggested EN: "Hee hee hee hee hee~ Fancy meeting you here~" -- fixed (水着の少女 is Urami; 4 ふ = 4 hees, as 0979/0982/0985)
- [x] **s038-1377**: 如月 「ふッ…、ふふふッ…。」 (a bitter laugh after Kyouichi forgets who he is). The EN "Heh... heh heh..." reads right for him, but the Laughs table only lists Kisaragi under はは. For ふふふ he falls under "everyone else", which means "Hee hee". Better to add Kisaragi to the ふふふ → "Heh heh" row with Mizuki and Mikado than to change the line. -- waived: reviewer keeps the line; a Kisaragi ふふふ row is a table ruling (user's call)
- [x] **s038-1497, 1502, 1540, 1545, 1570**: 杏子 「へへへ(ッ)」 is "Heh heh" here, but the table gives Kyouko's ヘヘヘ as "Hehehe". The table writes it in katakana and these lines use hiragana, so it's unclear whether the row applies. One ruling would settle it. Suggested EN: "Hehehe". -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] **0849–0852:** the staff's swimsuit call leads into Kyouichi's stretched shout and the crowd. -- waived: not a finding (positive note)
- [x] **0865–0878:** -- waived: not a finding (positive note)
- [x] **0903:** Fujisaki's line fits her teasing voice. -- waived: not a finding (positive note)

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
- [x] **0932** "Who's sulking? I'm not some brat." sounds like Kyouichi. -- waived: not a finding (positive note)
- [x] **1338 / 1408** "HAAA--!!" and **1342 / 1412** "<Power> of wind?" read on from the lines around them. -- waived: not a finding (positive note)
- [x] **1353** is an orphan fragment, probably never shown. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)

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
- [x] s054-0586 / s054-0779 - caption 真神学園―――新聞部部室 - Still "Magami -- Newspaper Club". Every other school caption says "Magami Academy -- ...". Fine if the box width forces it. - `Magami Academy -- Newspaper Club` -- waived: D18, "Magami Academy -- Newspaper Club" is 192 px (box 168)
- [x] s054-0685 / s054-1207 / 1235 / 1272 / 1275 - captions 北区―――如月骨董品店, 新宿区―――中央公園 - These are written "Kita Ward--Kisaragi Antiques" and "Shinjuku Ward--Central Park" with no spaces. Other captions use " -- " ("Toshima Ward -- Mejiro Fudou"). - `Kita Ward -- Kisaragi Antiques`, `Shinjuku Ward -- Central Park` -- waived: D18, the spaced forms are 180 px (box 168); tight "--" as s166-0121
- [x] s054-0577 / s054-0889 - 杏子 へへへッ - Both lines give "Heh heh". The Laughs table sets Kyouko's ヘヘヘ as "Hehehe". - `Hehehe.` / `Hehehe, sorry, sorry.` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] **New lines for the NDS port:** -- waived: not a finding (positive note)
- [x] **Continuity:** -- waived: not a finding (positive note)
- [x] **Voices:** they hold all chapter for: -- waived: not a finding (positive note)
- [x] **Branch repeats:** these are alternate branches, not breaks: Amano 0133-0179, Anko 0535-0553, the park scenes 1207-1275, Enkaku 1582-1677. -- waived: not a finding (positive note)
- [x] s054-1505–1510 (Kyouichi and Daigo in the Enkaku intro) is the same alternate block noted last round. The Japanese has the same speakers. -- waived: not a finding (positive note)

### s056-s064
- [x] s060-0245 / s062-0141 / s062-0146 - もうッ / しょーがないなァ (Komaki) - Komaki's exclamation is spelled "Geez" in s060-0245, "Jeez" in s062-0141 and "Jeez!" in s062-0146. Kyouko also says "Geez". - Use one spelling: "Geez, you're hopeless." / "Geez! Why'd you go and scare her!!" -- waived: Jeez/Geez same word, mixed game-wide; taste
- [x] s062-0395 - 屋上で待っているぞ、餓鬼共… (Raikaku) - "up top" is casual for archaic villain speech. - "I shall await you on the roof, brats..." -- waived: taste (屋上《うえ》: the ruby reading is followed)

### s066-s068
- [x] **s068-0570**: JP 「あたしたちが―――鬼道衆が力を貸してあげるから」 (the bewitching woman). The pause between "we" and "the Kidoushuu" is lost, and so is the sense that she is offering the clan's own power. Suggested EN: "We-- the Kidoushuu-- will lend you our power." -- waived: taste (the commas carry the apposition)
- [x] **s068-0836**: JP 「そう考えられるんじゃないかしら」 (Amano). The EN "Or at least, that's one way to see it." sounds less sure than the Japanese. It also sits a little oddly before her "Most likely..." at 0840. Suggested EN: "That's how I read it, anyway." -- waived: taste
- [x] **s068-1157**: In the JP this line is garbled text with a narration tag. The EN "That's an unusual pair." is the right guess, because it matches Inugami's line at 1088. In context it comes straight after Daigo's line in the classroom, with no speaker shown. It sits in what looks like a duplicate block that is probably never played (1148-1210, which also ends cut off). Nothing to change unless that block can actually be reached in play. -- waived: stray record in the duplicate hallway block, same class as the garbled-lines item (polish line 18)
- [x] **s066-0363**: The cut-off line works as an alternative version of 0338. -- waived: not a finding (positive note)
- [x] **s068-0135**: Reads straight on into the PS1 line at 0136. -- waived: not a finding (positive note)
- [x] **s068-0415, s068-0490**: Daigo's unease and Kyouichi's "What are we, kids?" are in character. Iwayama's "Did you say something, Kyouichi?" follows on from the second. -- waived: not a finding (positive note)
- [x] **s068-0532 and s068-0541**: Both sound right for the Edo period. "Princess Shizu" matches the glossary. The "offer" (申し出) at 0542 is the same word as Kozunu's "accept my offer" at 0879, so that callback still works. -- waived: not a finding (positive note)
- [x] **Edo vision, s068-0561-0584**: The voices stay distinct: -- waived: not a finding (positive note)
- [x] **Amano's Kozunu history, s068-0830/0834**: Reads on cleanly with the PS1 lines around it. -- waived: not a finding (positive note)

### s070-s072
- [x] s072-0011 - 努々忘れるな (Kozunu's dying words, archaic) - "Never, ever forget..." sounds a little childish for Kozunu's formal, archaic dying speech (the next line is an NDS/PS1 seam) - "Forget it not, not for a moment..." -- waived: taste
- [x] s072-0012 - continues the sentence started in 0011 - the capital "That" breaks the run-on from the split box - "that the battle between light and shadow has no end--" -- fixed (lowercase continuation of 0011)
- [x] s072-0095/0097 - 真実 / 真相 - "truth" appears twice in one sentence across the two boxes - 0097: "the real story may never come to light, not in all eternity." -- waived: taste

### s074-1
- [x] s074-0801 - こんにちは、美里様 - "Hello" is too plain for Hinano. Her other lines here are very formal ("It has been too long", "Please take care, all of you"). - "Good afternoon, Misato-sama." -- waived: taste

### s074-2
- [x] **s074-1583** - 美里 ]月日が流れるのが、あっというまだったわ… (a repeat of s074-1580, in the other ramen-shop branch). -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **s074-1567** "Karasu--." and **s074-1606** "...after all--." (old PS1 English): a dash followed by a period. Suggested EN: "Karasu--" and "Umon-kun has a strong will and a kind heart, after all--". -- waived: D33 (JP ―――。 = "--.")
- [x] **Voices:** Umon stays cocky ("I'm the great Raito Umon!", "Nice to meet ya"), with his crows/wings/hope speech intact. Karasu stays cold and preachy, Misato soft and polite, and Fujisaki's plea to Sagaya hits as hard as the Japanese. -- waived: not a finding (positive note)
- [x] **Seams:** the three "Shall we head to the ramen shop now?" lines are alternate branches, not repeats. The flashback clips (Karasu, Sagaya, Umon) read on cleanly into Misato's lines. -- waived: not a finding (positive note)
- [x] **Reveals:** none given away early. -- waived: not a finding (positive note)

### s076-s078
- [x] s076-0677 - 野良犬に、負け犬呼ばわりされたくない - Running gag: Kyouichi says 負け犬 to Daigo four times, and it's "loser" each time, with Daigo's comeback "Who're you calling a loser?" Here it switches to "underdog", which breaks the repeat. The stray-dog jab works without it. - "Who wants some stray dog calling us losers, right?" -- fixed (負け犬 = "losers", as the running gag)
- [x] s076-0439 - 美里 そうね… - "Well..." reads like she's hesitating. She is agreeing with Komaki's "let's hurry to the inn and rest." - "Yes, let's..." -- fixed ("You're right...", assent as in the story pass)
- [x] The old woman's Kyoto speech (0372/0376/0381/0385/0404) stays consistent. -- waived: not a finding (positive note)
- [x] Takashi's "Demon King Archbishop" in 0920/0921 matches Urami's Sanat Kumara in 0661. -- waived: not a finding (positive note)
- [x] Kyouichi's closing line s078-0054 fits his "this isn't bad once in a while" moment. -- waived: not a finding (positive note)
- [x] The windows line 0542 agrees with 0535 ("either the women's bath or the men's") and the 50% odds. -- waived: not a finding (positive note)

### s080-1
- [x] s080-0351 - 小蒔 「へへへ～ッ、よかったね、葵！！」 (pleased giggle) - "Heh heh!" is Kyouichi's smirking laugh. Everywhere else in the chapter Komaki laughs "Ehehe" (her えへへ in the Laughs table). - "Ehehe! Good for you, Aoi!!" -- waived: Komaki's hiragana へへへ = house "Heh heh" (28 of 36 lines, last round)
- [x] s080-1400 - 杏子 「事件…、ってわけじゃないけどね。」 - "Not that it's a big scoop" drops the word 事件 ("incident"). At the festival (s080-0468, s080-0491) she says "You could call it an incident" and Komaki asks "how is that an incident?", so the word is a small callback. - "Not that it's an incident or anything, though." -- fixed (事件 callback to 0468)
- [x] s080-0469: the "plate of yakisoba" offer leads into "a mere 500 yen" (s080-0472), which matches the 500-yen plate in s080-0397. -- waived: not a finding (positive note)
- [x] s080-0760/0768/0776 (Komaki reading the slips) and s080-1284 sound like Komaki. -- waived: not a finding (positive note)
- [x] s080-0850 ("little brat") sounds like Kyouichi. -- waived: not a finding (positive note)
- [x] s080-1024 splits its sentence into s080-1025 in the right order. -- waived: not a finding (positive note)
- [x] Urami's prophecy (bamboo, dragon, oni) comes back in Daigo's "まさかな" (s080-0209–0211). -- waived: not a finding (positive note)
- [x] Amano's late meeting with a friend (s080-0307) matches Maria's friend leaving for urgent work (s080-1176–1177). -- waived: not a finding (positive note)
- [x] The Cosmo Rangers' light leads into the alley ambush. -- waived: not a finding (positive note)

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
- [x] s086-1026 - 美里「行ってしまったわね…」(both Sayaka and Kirishima have just left) - "He's gone..." names only one person, and her next line is about "those two" - "They're gone..." -- fixed ("They're gone...")
- [x] s086-0879 (also s086-0120, s086-1220) - 美里「えェ…」 agreeing. At 0879 it answers "all of you have <Power> like Sayaka-chan?" - "Well..." sounds evasive, but she is saying yes and then explains - "Yes..." -- fixed (all three "Yes...", assent)
- [x] s086-0981 / s086-0994 - 帯脇「男女の桜井」 / 小蒔「ボクのコト、男女だって。むかつくヤツッ！！」 - 男女 is an insult. Komaki is cheerfully boyish, so "tomboy" carries no sting and her angry reaction reads too big - "Sakurai the he-she" / "He called me a he-she. What a jerk!!" -- waived: taste ("tomboy" carries the jab; her anger still fits)
- [x] **Callbacks:** the Tohno/Anko jokes land, and Misato's guilt over Hirasaka-san is kept. -- waived: not a finding (positive note)
- [x] **No early reveals:** Ryuu is described only as a non-Japanese youth who speaks Kansai dialect. -- waived: not a finding (positive note)
- [x] **Voices:** Maria (Fufufu, センセイ register), Iwayama, Takamizawa (~), Kyouko, the Cosmo Rangers and Tatewaki (Kekeke) all stay in character. -- waived: not a finding (positive note)
- [x] **Comedy:** the 盆と正月 (Bon and New Year's) gag, the salt-ramen gag and the "terrible → terrier" pun all land. -- waived: not a finding (positive note)

### s086-2
- [x] s086-1462 / s086-1463 - 我の邪魔を… / 我の邪魔をするものはあァァ… (the spirit repeats itself and draws the second one out) - the JP repeats the same phrase, but the EN uses two different verbs ("hinder" / "stand in my way"), so the echo is lost. - `Those who get in my way...` / `Those who get in my waaay...` -- waived: taste
- [x] s086-1532 / s086-1613 and s086-1534 / s086-1615 - あの方の創る獣の王国 / あの方の王国 (あの方 is a reverent "that one") - "that person" sounds flat and clinical for a possessed man in awe of his master. Without giving the master's identity away: - `The kingdom of beasts that one will create------` / `that one's kingdom--` -- waived: あの方 is plain (no emphasis dots); the s062 "MASTER" ruling covers あ・の・お・方 only
- [x] s086-1540 / s086-1621 - それより今は、彼女を探すのが先――― - "More importantly, right now finding her comes first--" is clunky. - `Anyway, finding her comes first right now--` -- waived: taste
- [x] s086-1520 / s086-1563 - きゃあッ / きゃッ (少女の声 / 少女, both Sayaka) - the same voice gets "Eeek!!" in one place and "Kyah!!" in another; the file uses "Kyah!!" elsewhere (s086-1451). - `Kyaah!!` at s086-1520 -- waived: different kana (きゃあ vs きゃ); 1563 fixed to "Kyah!!" last round
- [x] The repeated blocks (s086-1603–1680 repeat s086-1522–1599) and the jumps at s086-1449→1450 and s086-1489–1492 are other branches or replies. -- waived: not a finding (positive note)
- [x] "Ves... sel...?" at s086-1465 says what ウツワ says and adds nothing. -- waived: not a finding (positive note)
- [x] Voices hold all through: -- waived: not a finding (positive note)
- [x] Split sentences stay split in order: s086-1524/1525, 1553/1554, 1533/1534. -- waived: not a finding (positive note)

### s088-s090
- [x] s090-0017 - 小蒔 まさか…飛び降りる気じゃ…！！ ("no way, he's not planning to jump...?!") - "He's not going to jump...!!" can be read as Komaki stating he won't jump, which loses her alarm - suggested EN: "No way... Don't tell me he's going to jump...!!" -- fixed
- [x] s090-0015/0016 - 帯脇 獣になりたがってるのは―――、/ 俺様だけじゃねェ…、 - "Wanting to be a beast-- / that ain't just me..." is a stiff split. Komaki quotes the line back in s090-0026 and the callback still works, but it would read more smoothly as: "The one who wants to become a beast-- / ain't just me..." -- waived: taste (reviewer: the callback works)
- [x] s090-0115 (`>>*`, narration) - the Japanese is garbled (黷驍ﾈよ…), but it repeats s090-0113. The English "Don't you forget... this is only--the beginning." matches 0113 with "Kekeke" dropped, which is fine. No change needed. It's worth checking in game that this line is meant to show at all. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] **Voices:** Tatewaki's crude speech changes to archaic Orochi speech and back. Kyouichi is slangy throughout and calls Kirishima by surname, then "Moroha" once they fight together. Kirishima always says "Kyouichi-senpai". Sayaka is gentle; Komaki and Daigo stay in character. -- waived: not a finding (positive note)
- [x] **Names and laughs:** Kushinada, Susanoo and Orochi match the glossary. "Kekeke", "Heh heh heh", "Ehehe" and Misato's "Hee hee" all follow the laugh table. -- waived: not a finding (positive note)
- [x] **Callbacks:** "that bastard" and "not the only one who wants to become a beast" both carry through. -- waived: not a finding (positive note)
- [x] **Running jokes:** the Sakuragaoka hospital gag and the "Don't get carried away" line, used first on the hero and then on Kyouichi, both keep their punchlines. -- waived: not a finding (positive note)

### s092-1
- [x] s092-0050 - 杏子「へへへ…。ちゃんと読んでよねッ。」 - The laughs table gives Kyouko's ヘヘヘ as "Hehehe", but this line has "Heh heh...". - `Hehehe... Make sure you read it.` -- waived: hiragana へへへ = house "Heh heh" (the table's "Hehehe" is Kyouko's katakana ヘヘヘ)
- [x] s092-1187 - 少年「はははは…、あーはッはッはッ！！」 - Spaced "Ha ha" is only for Higa and Liu. This possessed boy should get the joined form. - `Hahahaha... Ahahaha!!` -- waived: はは spacing is ruled per listed character; 少年 is the possessor, whose 男の声 laugh is spaced too (s092-1373)
- [x] s092-0987 / s092-1286 / s092-1346 - captions 豊島区―――池袋東口 / 豊島区―――南池袋公園 / 豊島区―――廃屋 - The district prefix is handled three ways. 0001 has "Toshima Ward -- Ikebukuro", 0987 and 1286 drop the ward, and 1346 has "Toshima -- Abandoned House". If caption width allows, use one form. - `Toshima Ward -- Ikebukuro East Exit` / `Toshima Ward -- Minami-Ikebukuro Park` / `Toshima Ward -- Abandoned House` -- waived: D18, every Ward form is over the 168 px caption box (180-216 px)
- [x] s092-0626 - 京一「まッ、マリアせんせ狙いなら、…」 - まッ is "Well", not "Heh". Small, but every other まッ in the chapter is "Well". - `Well, if you're after Maria-sensei, you gotta behave better,` -- fixed (まッ = "Well")
- [x] Ryuu's Kansai voice stays consistent. -- waived: not a finding (positive note)
- [x] Amano's possessed turn builds as it should: the "Eri-chan?" double-take, the "if you're human" line, and the reveal of the man's voice. -- waived: not a finding (positive note)
- [x] At 1328, "back at the cemetery" for 公園 is a sensible clarification, since they're now in a park. -- waived: not a finding (positive note)
- [x] Urami's 憑いてる/付いてる pun at 0795–0796 survives as "haunting / hanging with you". -- waived: not a finding (positive note)

### s092-2
- [x] s092-1387 - せいぜい無様に逃げ回ることだな ("you'd best run around pathetically") - reads fine, but drops the sneer in せいぜい ("you'd best") - optional: "If you don't want to get eaten, you'd best run around like the pathetic fools you are!!" -- waived: optional (fixed "want to" last round)
- [x] The two new NDS lines (>>* 1385 and 1387) fit with the PS1 lines around them (1380, 1381, 1384, 1386). The 男の声 villain sounds crude and taunting throughout. -- waived: not a finding (positive note)
- [x] 1395–1400 repeat, but they are alternative branches, so not a continuity break. -- waived: not a finding (positive note)
- [x] Amano's laughs follow the Laughs table: 1410 ふふふ = Hee hee, 1412 ふふふふ = Hee hee hee, and in the previous part 1369 フフフ = Hee hee hee. -- waived: not a finding (positive note)
- [x] 1389 uses the glossary term "possessor" for 憑依師. -- waived: not a finding (positive note)
- [x] Amano's lofty "end of the century" speech (1401–1406) is meant to sound out of character because she is possessed. Kyouichi's and Komaki's replies at 1407–1409 call that out. -- waived: not a finding (positive note)
- [x] Voices hold all part long: Kyouichi stays slangy, Daigo calm, Komaki says "Amano-san", and Kirishima's "Y-Yes!!" keeps the stammer. -- waived: not a finding (positive note)

### s094-s096
- [x] s094-0776 - (narration) `し、`, a stray fragment between two identical Kyouichi lines - the NDS-new EN "and," would show as an empty-looking box if it's ever reached; it looks like leftover data - leave the EN empty, or check whether it can be reached and keep "and," only if it's never shown. -- waived: stray fragment, tracked by the garbled-lines item (in-game check)
- [x] s094-0499 - 本当はわかってるんじゃないの？ (spread over 0500 and 0501) - the question opened in 0499 ("don't you already know") never closes: 0501 ends "far too many of them..." with no question mark - 0501: "far too many of them...?" -- fixed (0501 closes the question)
- [x] s094-0276 / 0293 - 憑き物が落ちたのね, said to the whole group - "the tsukimono has left you" reads as one spirit leaving one person - "Thank goodness... the tsukimono have left you all!!" -- waived: taste ("you" covers the group)
- [x] 0111 continues Misato's 0110 sentence. -- waived: not a finding (positive note)
- [x] 0261, 0271 and 0334 keep Ryuu's Kansai voice. -- waived: not a finding (positive note)
- [x] 0569–0570 finish the grandpa sentence started in 0568. -- waived: not a finding (positive note)
- [x] 0729 is the Misato branch of Kirishima's line. -- waived: not a finding (positive note)
- [x] s096-0077 leads into 0078. -- waived: not a finding (positive note)
- [x] s096-0102 "You..." doesn't reveal who the figure is. -- waived: not a finding (positive note)
- [x] Ryuu: folksy, "Hey now", "ain't", laughs spaced "Ha ha". -- waived: not a finding (positive note)
- [x] Kyouichi: slangy, "Eri-chan". -- waived: not a finding (positive note)
- [x] Daigo: formal with Amano. -- waived: not a finding (positive note)
- [x] Kirishima: "Kyouichi-senpai". -- waived: not a finding (positive note)
- [x] Amano: "Aoi-chan", "Hee hee". -- waived: not a finding (positive note)

### s098-1
- [x] s098-0374 - 藤咲 「{pr06}なら、きっとそういってくれるって、」 (that the hero would surely say so, which she believed deep down) - "You'd say that for sure, {pr06}--" reads like a prediction, not the first half of "I believed that" in 0375. - `That you'd say that, {pr06}--` -- waived: taste
- [x] s098-1378 - 醍醐 「何がどうなっているのか…わからない。勿論、心当たりもない」 - "we don't know. And of course, we have no idea why." says the same thing twice. - `That's just it... we don't know either. And of course, we can't think of any reason.` -- waived: taste
- [x] s098-0763 - 八剣 「くくッ、」 - The laughs table gives "Heh heh" for クク-type laughs, and 0014 ククッ is "Heh heh". This line has a single "Heh." - `Heh heh. Looks like the dog...` -- fixed (くく = "Heh heh", as 0014)

### s100-s102
- [x] s100-0198 / s100-0278 (`>>*`) - JP: 蓬莱寺京一を殺したこの技…、この俺様の鬼勁でなッ！！ ("with this move that killed Kyouichi... my Kikei!!"). Problem: the line only works if read straight on from 0197, "You get to die first." On its own, "By the move..." is stiff. In the 0278 branch, a "......" from Mibu comes just before it. Suggested EN: "With the very move that killed Kyouichi Houraiji... my Kikei!!" -- waived: taste (reworded last round)

### s104
- [x] s104-1004 (`>>*`) - (narration) 「、あたし～、そろそろ行くわね～。」 - Not changed since the last review. The speaker tag is narration, but the words are Urami's, and the Japanese opens with a stray comma. The English repeats 1002 (probably another branch). Check in game that the box doesn't show Urami's line with no name. - keep `I'll~ be going now~` -- waived: stray fragment, tracked by the garbled-lines item (in-game check)
- [x] s104-0367..0373 - 裏密 Onmyoudou lecture - Over 7 boxes the English sentence gets lost: "taking all things in creation~," never gets its verb. It's a PS1 line and it does sound like Urami rambling, so no story break. - optional: `Onmyoudou is~... for all things in creation~,` -- waived: optional (reviewer: no story break)

### s106-1
- [x] s106-1070, s106-1181 - 導摩 ひひ - "Hee hee" is a giggle and too cute for the menacing old sorcerer. ひひ is not in the Laughs table. - "Heh heh, I desire chaos..." / "Heh heh... What I desire is..." -- waived: D38 (ひひ = "Hee hee")
- [x] s106-0953, 0958, 0966, 0974, 1063, 1175, 1055 - ――― at line end - writes "--." or "--,", which doesn't match the chapter's usual bare "--" ("So bright--", "Fuyou--!!"). - "then I--" / "Mikado--" / "No--" / "As you wish--" / "Indeed--" / "And--" -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] s106-1069 - 導摩 あの御方とやら - "that great one" loses the sarcasm of とやら; the parallel line 1180 has it ("that 'great one' of yours"). - "Whatever did this 'great one' of yours fill your head with?" -- waived: taste
- [x] s106-0207, 0988, 1083 (captions) - ward labels differ: "Chiyoda Ward -- Hibiya Park", "Hama-rikyuu Gardens" (中央区 dropped), "Koutou -- Tomioka Hachimangu" ("Ward" dropped). - Make them one pattern if box width allows: "Chuuou Ward -- Hama-rikyuu Gardens", "Koutou Ward -- Tomioka Hachimangu". -- waived: D18, Ward forms 192-204 px (box 168)
- [x] s106-0173, 0201, 0272, 1099 (Murasame), 0082, 1075 (Kyouichi), 0094 (Komaki) - それより - "More importantly" appears again and again and sounds stiff from the casual speakers. - Murasame/Kyouichi: "Anyway," / "Never mind that,"; Komaki: "Anyway, yesterday, Murasame-kun..." -- waived: taste

### s106-2
- [x] s106-1304 - 大切な人が志半ばで死に至るという、(the sentence goes on into 1305: 啓司が天に現れた) - This line is the same as s106-1242 in the other branch, which ends with "--". This one doesn't, so the long subject runs straight into "appeared in the heavens" in the next box and reads clumsily. The two branches should match. - "A few years ago, a revelation that someone... dear to me would die with their dreams unfulfilled--" -- fixed the other way: 1242 drops its "--" to match 1304 (the clause runs on into "appeared in the heavens.", fixed so in d38cd6b)
- [x] This part is a second branch of the Tomoaki's Shadow exit and Akizuki's backstory: s106-1270–1307 mirror s106-1208–1245 in part 1. Apart from 1304, the English is identical. -- waived: not a finding (positive note)
- [x] No `>>*` (NDS-only) lines here. Every line reuses the PS1 English. -- waived: not a finding (positive note)
- [x] Names match: Murasame calls him "Masaki", Mikado says "Akizuki-sama", and Tomoaki says "Shii-chan". -- waived: not a finding (positive note)
- [x] Terms follow the glossary: "queen" for オカマ, "Evil Star", "Onmyoudou", "Head of the East". -- waived: not a finding (positive note)
- [x] Voices hold: Tomoaki camp, Mikado formal, Murasame easy with the stressed "JOB", Kyouichi slangy, Misato gentle, Akizuki quiet and polite. -- waived: not a finding (positive note)
- [x] The part ends mid-backstory at 1307. The branch picks up again at s106-1246 in part 1, so nothing is cut. -- waived: not a finding (positive note)

### s108-s110
- [x] s110-0010, 0028, 0032, 0041, 0042, 0045, 0050, 0054, 0056, 0066, 0106 - Doushin/Ryuuzan flashback and story lines. Problem: a dash is followed by more punctuation ("That brat--,", "Let's see--.", "shows itself in the heavens once more------."). Everywhere else in the chapter the dash stands alone. Suggested EN: drop the trailing `,`/`.`, e.g. "That brat--", "Let's see--", "And take this baby with me--". -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] s110-0688 - 老人 says それこそ…, leading into "unless you could go back in time". Problem: "Truly..." doesn't lead into the next line, "Not unless you could go back in time...". Suggested EN: "But once you're dead, it's all for nothing. Unless, of course..." -- waived: taste
- [x] s110-0649 / s110-0651 - 比良坂 says …そうですよね (resigned, after the hero's reply). Problem: "...Of course." can read as agreeing with him, so her hurt resignation is lost. Suggested EN: "...I thought so." -- waived: taste ("...Of course." reads resigned)
- [x] s110-0908 - 田中 laughs ははは. Problem: "Ha ha ha" is spaced, but the Laughs table keeps spaced laughs for Higa and Liu. Suggested EN: "Hahaha, is there really someone like that?" -- waived: はは spacing is ruled per listed character; 田中 unlisted (as 八剣, 道心, 紫暮)
- [x] **s110-0260:** Misato says "Ryuuzan-san", the same address as in s082 and chat. -- waived: not a finding (positive note)
- [x] **s110-0363:** Daigo's cut-off line. -- waived: not a finding (positive note)
- [x] **s110-0524:** Kyouichi's line. "hakkei" matches the glossary. -- waived: not a finding (positive note)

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
- [x] s116-0330 - `{pr26}―――。` - stray period after the dash; every other girl's opening line is just `{name}--` - `{pr26}--` -- waived: D33 (JP ―――。 = "--.")
- [x] s116-0019 / s116-0093 - 桜ヶ丘中央病院―――病室 / ―――ロビー - the two hospital captions don't match: 0019 drops "Hospital" entirely and 0093 drops the dash. Separately, the street captions mix `Shinjuku Ward--Shinjuku-dori` (no spaces) with `West Exit -- By the Tree` and `Shinjuku Ward -- 1-chome` (spaced) - 0019 `Sakuragaoka Hospital -- Sickroom`, 0093 `Sakuragaoka Hospital -- Lobby`; use one dash style in all captions (width allowing). -- waived: D18 ("Sakuragaoka Hospital -- Sickroom" 192 px, box 168); tight "--" as s166-0121
- [x] s116-0719 / s116-0723 - ナンセンス - the two parallel Urami branches say it differently, "tactless" in one and "absurd" in the other. Optional: pick one, e.g. "absurd" in both. -- waived: optional (different lines)

### s118-1
- [x] s118-1375 (`>>*`) - JP: あいつのいうことは、いまいち的を射《え》んな. Daigo means Urami's talk is hard to follow or never gets to the point. - Problem: "never quite hits the mark" reads as "she's wrong". The next line has Kyouichi say normal people "can't understand what she says", which is about her being hard to follow, so the two lines don't quite connect. - Suggested EN: "I can never quite tell what she's getting at." -- waived: ruled in line review (polish line 6)
- [x] s118-0865 / s118-1015 (caption) - JP: 新宿駅西口―――カフェテラス - Problem: "Shinjuku Station" is dropped. The `--` spacing also doesn't match the other captions: s118-0895/1060 "Shinjuku Ward--Shinjuku-dori" vs s118-1238 "Class 3-C -- After School". - Suggested EN: "Shinjuku Station West Exit--Cafe Terrace" if the width allows, and one `--` style across all captions. -- waived: D18 ("Shinjuku Station West Exit--Cafe Terrace" 240 px, box 168)
- [x] s118-0308/0309 (`>>*` seam) - JP: {pr05}の… / {pr05}だけの、看護師さん - Problem: "{pr05}'s..." followed by "...{pr05}'s very own nurse..." says the name twice in a row. It's faithful and reads as a restart, but it's a little clunky. - Suggested EN (optional): "...your very own nurse, {pr05}..." -- waived: optional (faithful restart)
- [x] **Continuity:** each `>>*` line reads on from the PS1 line before it. -- waived: not a finding (positive note)
- [x] **Voice:** each `>>*` line keeps its speaker's voice: Marie in third person, Urami's `~`, Hinano's "Nee-sama", Kyouko's sass, Maria's formal register. -- waived: not a finding (positive note)
- [x] **Reveal check:** Sera's red-uniform hint and Maria's "land where my clan sleeps" are both in the Japanese, so nothing is given away early. -- waived: not a finding (positive note)
- [x] **Emotion:** the confession beats hold, and the Kyouichi "I like you, man" gag still lands. -- waived: not a finding (positive note)

### s118-2
- [x] s118-1656, s118-1657 (`>>*`, narration) - JP is leftover tails of other lines: 「ぞ、{pr02}！！」 is the end of 1655 and 「挨拶にいかんとなァ」 is the end of 1576 - the EN copies the tails ("go, {pr02}!!" / "have to go pay my respects."). They sit between Daigo's "Let's go" and a repeated block, so they're probably never shown. If they can be shown, a narration box with half a sentence reads as broken. Suggested: check whether they can show; if they can, use the full lines ("Let's go, {pr02}!!" / "I ought to bring them some fine sake when I pay my respects.") or keep them as they are if they're dead data. -- waived: stray fragments, same class as the garbled-lines item (polish line 18)
- [x] s118-1565 - 美里もいうようになったな (Kyouichi speaking to Misato) - the third person "Misato's learned…" feels slightly off when he says it to her face. Suggested: "Heh heh, you've learned to talk back, Misato." -- waived: faithful (the JP is third person too)
- [x] s118-1637 / s118-1718 - Rikudou's フフフ is rendered "Hee hee" per the "others" row of the Laughs table. It's correct under the ruling but soft in the middle of a menacing speech. No change unless the controller wants a Rikudou row (e.g. "Heh heh heh", the same as her ククク). -- waived: D36 (characters other than Maria keep their own laugh)

### s120
- [x] `s120-0439` - caption 杉並区―――工事現場 - "Suginami Ward--Building Site" has no spaces around `--`. Every other caption uses " -- " ("Edogawa Ward -- Meki Fudou", "Oribe Shrine -- Walkway"). - suggested EN: "Suginami Ward -- Building Site" -- waived: D18 ("Suginami Ward -- Building Site" 180 px, box 168; tight "--" as s166-0121)

### s122-1
- [x] **s122-1123** - JP 杏子 そうねェ… (Kyouko agreeing with Misato that the autumn festival "feels so long ago") - "Let's see..." sounds like she is thinking it over, not agreeing, so the line reads a little off before her yearbook remark in 1124. - suggested EN: `Yeah...` -- fixed ("Yeah...", assent)

### s122-2
- [x] s122-1413 / -1478 parallel - ワタシは、アナタを…… (she breaks off before a confession, or before "kill") - "I... toward you, I......" reads clumsily - "I... you, I......" or "I... I've always...... you......" -- waived: reworded last round ("I... What I feel for you......")
- [x] s122-1385 - 私も行った方がいいとおもうわ (she agrees with the others that he should go) - "I think you should go too" can be read as Misato coming along - "{pr01}... I agree. You should go." -- fixed ("I agree. You should go.")
- [x] s122-1399 - 来て…くれたのね - "You came... for me." gives away her feelings too early and doesn't flow into "I wonder which the real me truly wanted" - "So you came... after all." -- waived: taste (くれた is "for me")
- [x] The two `>>*` lines (s122-1524 and its repeat s122-1589) read straight on into the PS1 lines on both sides. They keep the "wish" (望み) motif and Maria's voice. -- waived: not a finding (positive note)
- [x] The second half (s122-1531 onward) repeats Maria's speech as the other branch, as expected. -- waived: not a finding (positive note)
- [x] Maria's voice stays consistent all chapter: "I" for her self-references, Fufufu/Fufu as ruled, formal and wistful. -- waived: not a finding (positive note)
- [x] The reveal that she is a vampire is delivered at this point as the script intends. -- waived: not a finding (positive note)
- [x] Kyouko's farewell keeps its emotional weight. Kyouichi, Daigo and Komaki stay in voice. -- waived: not a finding (positive note)

### s124-s136
- [x] **s128-0036** (also 0027, 0028, 0032). JP: Jill's flashback line, あのお方の求める《器》. Problem: these flashback lines are new NDS lines that copy earlier lines, but their English drifts from the originals the player has already seen. The plainest case: s062-0327 says "I must complete the <Vessel> my MASTER seeks, no matter what.", but here it reads "We must complete the <Vessel> that HE seeks". There are smaller changes too: s034-0530/0531 say "holds" and "human knowledge" but here it is "houses" and "human understanding"; s060-0892 says "can become" but here it is "could become". A flashback should quote the original word for word so the player recognises it. Suggested EN: copy s034-0530, s034-0531, s060-0892 and s062-0327 exactly ("I must complete the <Vessel> my MASTER seeks, no matter what."). -- fixed (all four now quote s034-0530/0531, s060-0892, s062-0327)
- [x] **s126-0006** (PS1 line). JP: 見せてもらうよ、{pm}くん, Karasu saying he'll be watching. Problem: "Let me see, {pm}-kun..." reads like the filler "let me see...", not a taunt that leads into the next box. Suggested EN: "I'll be watching, {pm}-kun..." (0007 "what becomes of this city you all believe in--" still follows on). -- waived: taste (0007 follows on)
- [x] **s134-0666** (new NDS line). JP: (narration) 顔も / (a fragment). Problem: "Even the face" comes after "Let's go!!" with nothing after it. The Japanese is a fragment too, so this may be a leftover string. Unsure: check it in game. If it shows on screen it reads as an orphan line. Suggested EN: no change until the context is known. -- waived: stray NDS fragment at the script end, same class as the garbled-lines item

### s138-s142
- [x] **s138-0234**: か《・》っ《・》こ《・》付《・》き《・》の《転校生》. "BRACKETS and all" in caps still reads oddly. Suggested EN: `Either way, he's a <Transfer Student>, brackets and all...` -- waived: D33 keeps caps for the emphasis dots
- [x] **Dash punctuation**: many lines still end in "--." or "--,". These include s138-0373 (`{pr29}--. Don't. Trust. Her.`) and s140-0036, 0043, 0044, 0078, 0088, 0089 and 0109. s140-0043/0044 "You too------, / and me too------." is still clunky. Suggested EN: drop the trailing `.`/`,` after the dashes; `You too--` / `and me too--`. 0044 could also be `and I, too--`. -- waived: D33 (JP ―。 = "--.", dash runs keep the JP length)
- [x] **s142-0129**: narration 「壬生」 still has no EN, so the file shows "(untranslated)". It is probably a stray tail record. Please confirm the game never shows it. -- waived: stray tail record, tracked by the garbled-lines item (polish line 18)
- [x] **s138-0776 / 0786**: the new NDS narration lines still mix tenses: "appeared" next to "She's holding" (0778) and "watches" (0786). The PS1 lines around them mix tenses too. Polish only. -- waived: tense follows the PS1 narration (waived before)
- [x] Maria's laugh is now "Fufufu" all through, as D25 requires (s138-0246, 0254, 0275, 0285, 0290, 0603, 0630). -- waived: not a finding (positive note)
- [x] s140-0093 now reads "we never did keep that promise". -- waived: not a finding (already fixed)
- [x] s142-0124/0125 now reads "To our-- / graduation ceremony at Magami Academy--". -- waived: not a finding (already fixed)

### s144-1
- [x] s144-1345/1346 - あたしだけじゃなく、たくさんの子ども達に夢を与えるような、そんなヒーローでいてね - The `>>*` line itself is fine, but the next PS1 line says "hero" again and adds a second "be..." clause ("...a hero who gives dreams to lots and lots of kids-- / that's the kind of hero I want you to stay, okay...?"), so the pair reads clunky. - 1346: "Please stay that kind of hero, okay...?" -- waived: taste
- [x] s144-0880 - 小蒔 へへへッ - Rendered "Heh heh". The laugh table gives Komaki "Ehehe", and ヘヘヘ is "Hehehe" elsewhere. - "Hehehe..." -- waived: Komaki's hiragana へへへ = house "Heh heh" (fixed so last round)
- [x] s144-1065, 1167, 1272, 1287, 1291, 1295, 1323, 1324, 1347 - PS1 lines end with "--." (dash plus period). Elsewhere in the chapter a cut-off ends with a bare "--". - Drop the period: "{pr07}--", "And yet--", "Uh-huh--", etc. -- waived: D33 (JP ―。 = "--.")

### s144-2
- [x] s144-1532 - …{pm}…君 - "...{pm}...kun." has no hyphen. Everywhere else the honorific is written "-kun". - `...{pm}...-kun.` -- waived: fixed the other way last round ("...{pm}...kun.", no hyphen after the ellipsis)
- [x] s144-1659 - ワタシは、アナタを…… (cut off before the verb) - "I... toward you, I......" is clumsy: the second "I" muddles the half-finished confession. - `I... you......` -- waived: reworded last round ("I... What I feel for you......")
- [x] s144-1438 - 心《・》 is rendered "HEART" in capitals, but 1439 and 1466 have plain "heart". 1569 "THOUGHT" uses capitals for emphasis dots the same way, so this is probably the house convention. Left as is. -- waived: D33 caps emphasis (reviewer leaves it)
- [x] Fuyou: formal and archaic. -- waived: not a finding (positive note)
- [x] Hirasaka: soft, says "Ehehe". -- waived: not a finding (positive note)
- [x] Amano: crisp and teasing, "Hee hee hee" as the Laughs table rules. -- waived: not a finding (positive note)
- [x] Maria: "I", "-kun". -- waived: not a finding (positive note)
- [x] Inugami: terse, "Heh". -- waived: not a finding (positive note)

### s146-s148
- [x] s146-0222, s146-0882 - 明日香学園(高校)正門前 - "Asuka Gate" leaves out "Academy". Next to "Asuka Park" (明日香公園, a separate place), the short "Asuka X" captions read like places in the park, and "Asuka Courtyard" (s146-0738) and "Asuka Schoolyard" (s146-1151) have the same problem. - "Asuka Academy Gate -- After School" if the box has room (same for Courtyard and Schoolyard). -- waived: D18 (Asuka captions over the 168 px box)
- [x] s146-1072, 1076, 1085, 1086, 1089, 1094 - ―――。 and ―――、 - These PS1 lines end in "--." or "--,", and the style mechanics turn ――― into plain "--". - "Let's see--", "And take this baby with me--", "But the ties binding this kid--", and so on. -- waived: D33 (JP ―。/―、 = "--." / "--,")
- [x] s146-0148, s146-0176 - Higa's へへへッ - "Heh heh" is two beats for three へ, and the Laughs table has no row for Higa's へへへ. - "Heh heh heh" (or have the glossary rule on it). -- waived: hiragana へへへ = house "Heh heh" (as Kyouko and Komaki)
- [x] s146-1283 - 止めろ…{pm}くん - Higa calls the hero by bare surname everywhere else. The Japanese does say くん here, so the -kun is faithful and only sounds odd in Higa's voice. - Keep it per the honorific ruling, or "Stop... {pm}." if the controller treats this as a slip in the Japanese. -- waived: JP has くん; kept faithful
- [x] s148-0074, 0079, 0084 - Narutaki's dojo lines - He speaks without contractions all through the dojo scenes ("It is late", "I am looking into them"), then switches to "They're treated", "don't push yourself", "Don't get any foolish ideas". A small register drift, all in PS1 lines. - "They are treated, but you must not exert yourself yet." / "do not push yourself." / "Do not get any foolish ideas." -- waived: taste, voice not broken
- [x] s148-0091, s148-0100 (and s146-0984 `_`) - The Japanese has stray `wc` and `_` characters, probably extraction leftovers. The English is fine; this is only for the controller. -- waived: not a finding (extraction note; EN fine)

### s150-s152
- [x] s152-0119/0121 - あの時からよね…{pm}くんが、転校しようと考えてたの…って - "started" comes twice ("It started back then" … "That you started thinking"), and the "That…" clause hangs off two lines back. - 0121: "That's when you started thinking about transferring, isn't it, {pm}-kun..." -- waived: taste
- [x] s152-0102 - この古武道の表《おもて》の―――陽の技 - "the front of this ancient art" reads oddly; it is the light side set against Narutaki's shadow side. - "I believe you should learn what Genma learned: the light side of this ancient art--" -- waived: taste (表 "front" is set against the yang techniques in 0103)
- [x] s152-0163 - 相変わらず、無駄な労力をかけんのが好きだな - Kamui says "You sure…" in 0160 and again three lines later. - "Same as ever. You just love wasting your effort." -- waived: taste
- [x] s152-0014 - ひ…が…くん… - "Hi... ga... kun..." is missing the honorific hyphen the other lines use. - "Hi... ga... -kun..." -- waived: as s144-1532 (no hyphen after an ellipsis)
- [x] **NDS seams:** Higa says {pm}, Satomi says {pm}-kun and Narutaki says {pn}-kun, all as in the Japanese. -- waived: not a finding (positive note)
- [x] **Voices:** Sanokusa is smug, Higa is earnest, Satomi is soft and cheerful. Narutaki is formal with the hero and casual with Kamui, who is gruff. -- waived: not a finding (positive note)
- [x] **Callbacks:** the father's voice repeats ("Stay strong… Stronger than anyone…") and both farewells match. Satomi's "don't forget us" leads into "We won't--I won't forget you". -- waived: not a finding (positive note)
- [x] **Laughs:** Higa's laugh is spaced "Ha ha ha", as the glossary rules. -- waived: not a finding (positive note)
- [x] **Reveals:** nothing is given away early. Genma being the hero's father, the hint at Mibu's sick mother and the hint at Kamui's pupil all follow the Japanese. -- waived: not a finding (positive note)

### s154
- [x] s154-0870 / 0876 / 1255 / 1262 - そうそう (agreeing with the hero) - "Yeah, yeah." sounds impatient in English. It sits right before the new NDS line "Fortune-telling is for women and kids.", where Kyouichi is agreeing with the hero, so it pulls the wrong way - suggested EN: "Right, right." -- waived: taste
- [x] s154-1463 (>>*, narration) - ､ぜ、{pr00}。 (a leftover piece of 行こうぜ) - The English "go, {pr00}." copies the broken Japanese. It looks like a dead entry, but if it ever shows on screen it reads as a stray scrap. Only s154 has it - suggested EN: leave as is if unreachable, otherwise "Let's go, {pr00}." -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s154-0557 - マリアせんせは、前の英語の担任に代わって、 - The line ends in "..." and the next line ("She only came here three months ago, but...") starts a new sentence, so the split reads choppy. This is a PS1 line - suggested EN: "Maria-sensei took over from our old English teacher..." -- waived: taste (PS1 split)

### s156-s164
- [x] s160-0778 `>>*` (narration) - `井・コスモレッド）`, the cut-off tail of a cast caption (`（紅井・コスモレッド）`) - the English "Cosmo Red)" leaves a stray closing bracket. If players can see this line it reads as garbage; if not, it doesn't matter. Check whether it can be reached. If it can, suggested EN: "(Akai / Cosmo Red)", or match the other cast captions. -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s162-0183 (narration) - `れは、嬉しゅう御座います。`, a cut-off copy of the end of s162-0182 - still untranslated. It is probably unreachable leftover data. If it can be reached, suggested EN: "...would make me very happy." -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] s160-0196/0197 - the Japanese tags these lines `御門` (Mikado), but they are clearly Murasame speaking ("You sure say harsh stuff with a straight face", "long as our 'Masaki' is safe"). Next come 0198 Mikado "……" and 0199 Murasame "What?" The English voice is correctly Murasame's. The wrong name label comes from the Japanese data, not the translation. Note it, and override the tag only if the project allows. -- waived: speaker tags follow the Japanese (native tag)
- [x] All 42 `>>*` lines fit their surroundings: -- waived: not a finding (positive note)
- [x] Continuity holds: -- waived: not a finding (positive note)
- [x] The comedy lands: "idi-- a certain kind of person" and Akai's sneezes. -- waived: not a finding (positive note)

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
- [x] s170-0745 (`>>*`, narration) - 「でも / 思ってるのか？」, a fragment echoing 0740 - still unchanged: "...you think?" makes no sense if a player ever sees it - "...you think you can win?" (or leave it if the line can't be reached). -- waived: stray fragment, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] 0092 now "--All right." -- waived: not a finding (already fixed)
- [x] s172-0097 now "Oh, this." -- waived: not a finding (already fixed)
- [x] 0028 now "Botanical Garden" -- waived: not a finding (already fixed)
- [x] 0400 now has her "~" -- waived: not a finding (already fixed)

### s174-s178
- [x] `s174-0297` (narration, `>>*`) - the Japanese is a lone ｗ - the English still shows a lone "w", carried over from the last review. Check in game whether this box actually displays. If it does, blank it or keep it the same as the Japanese. -- waived: stray glyph, tracked by the garbled-lines item (nothing draws, polish line 18)
- [x] `s174-0065` (Kyouko) - へへへッ - the English is "Heh heh.", but the new line `s174-0156` has the same laugh as "Hehehe". The glossary Laughs table gives "Hehehe" for Kyouko. Suggested: **"Hehehe. Hiya!"** -- waived: hiragana へへへ = house "Heh heh"; 0156 is her katakana ヘヘヘ, which the table gives "Hehehe"
- [x] Captions for 真神学園――― use two forms in this file. "Magami -- Main Gate", "Magami -- Newspaper Club" and "Magami -- 1F Hallway" (s178-0321, `>>*`) use the short form, while s178-0093 and s178-0238 use "Magami Academy -- Rooftop". s174-0001 and s174-0701 also have "Ward--" with no spaces, while the others use " -- ". Pick one form for all captions, for example **"Magami Academy -- 1F Hallway"** and **"Shinjuku Ward -- Central Park"**. -- waived: D18, the spaced/Academy forms are over the 168 px box; tight "--" as s166-0121
- [x] **New lines and seams:** -- waived: not a finding (positive note)
- [x] **Setups and callbacks:** the fever runs through the chapter until Kirishima collapses; Sayaka's jealousy pays off at s176-0102; the promise to Kyouko pays off at s176-0240; the remedial-class gag carries to Daigo at 0498. -- waived: not a finding (positive note)
- [x] **Reveals:** Maria's and Inugami's true nature come out only in s178, where the Japanese states them. -- waived: not a finding (positive note)
- [x] **Voices:** Kyouichi, Komaki, Misato, Maria ("Fufufu"), Kyouko, Urami (with "~"), Sakuma and Inugami all stay in character from start to end. -- waived: not a finding (positive note)

### s180-s210
- [x] s210-0066 - 僕も自分の力で自分の街を――― (Kirishima: "I want to protect my own town with my own strength too") - "I too, with my own strength, my own town-----" reads like translationese, and the eager-junior voice goes flat. The PS1 line after it starts "and the things precious to me...", so this line has to lead into it. - "I want to protect my own town with my own strength too-----" -- waived: reworded in d38cd6b; the cut-off mirrors the JP
- [x] s180-0162 - 君は、{pr29}たちの未来を―――人間たちの行く末を、 (Inugami to Maria: "the future of {pr29} and the others, of humanity") - "The future of {pr29} and others" is clumsy, and "and others" sounds like a list. - "The future of {pr29} and the others--of all humanity--" -- waived: ruled in the story pass (polish line 44: "and the others" did not fit the hand-set row)
- [x] s210-0037 - わたし…、夢があるの。 (Hirasaka: "I... have a dream.") - In the Japanese the pause comes after わたし; the English moves the pause before "I", which loses the shy stammer. - "I... I have a dream." -- waived: taste
- [x] s206-0118 / s208-0090 - narration `ｬ蒔・驚・制冬）両方` / `違い` - both lines are marked "(untranslated)" and look like junk or label data. Only a problem if players can see them in game, so check that they never appear. -- waived: junk JP, tracked by the garbled-lines item (none shows in game, polish line 18)
- [x] Seams between NDS-only lines and PS1 lines: -- waived: not a finding (positive note)
- [x] Callbacks match the earlier English: -- waived: not a finding (positive note)
- [x] Voices hold all chapter: Shigure ("you lot", Wahahaha), Komaki/Misato/Daigo address terms, Umon, Takamizawa ~, Magatsu's crude speech. -- waived: not a finding (positive note)
- [x] Maria's despair and Kurusu's grief over his wife come through as strongly as in the Japanese. -- waived: not a finding (positive note)
- [x] No later reveal is given away. -- waived: not a finding (positive note)
