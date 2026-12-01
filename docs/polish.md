# Polish pass (deferred Minor findings)

Tick each line when fixed or ruled out. Release needs none unticked (phase 9).

## Line review of the 718 NDS-only lines (2026-12-01, work/review/new_N.report.md)
- [x] s022-0661, s022-0667, s044-0119, s118-1375: いまいち的を射んな = "doesn't quite hit the mark / get to the point" (doubt, not confusion)
- [x] s022-0912: "Oops, her way of talking rubbed off on me."
- [x] s022-1566: "Just another ordinary day..."
- [x] s050-1150: drop the repeated "(Demon Path)" gloss after Kidou
- [x] s050-0715: "W-Whatever! So what?"; s050-0634: "Geez, she's always in such a rush."; s050-0611: "that I leave for you all to judge."; s050-0632: "I've gotta sweep the shrine grounds."
- [x] s044-1354: past tense "I was little careless." (Alan's broken English, as PS1 "I am little careless"; kept 2026-12-01 over the phase-7 review's grammar note); s038-0874: keep Kyouichi's childish ボク ("I promise I'll be good...")
- [ ] s054-1388: 岩角《こいつ》 -> "this guy"; s068-0584 "With us, the Kidoushuu--"; s068-0561 "Here I come!!"; s068-0572 "darkness"; s062-0327/0328 あのお方 "the one I serve"
- [x] s080-1510: "besides, it looks like they've come back!"
- [ ] s116-0192/0193, s116-0367, s116-1049: tense/doubling; s104-0732 plant-jumping ninja trope; s100-0207, s118-1203 "------" -> "--"
- [ ] s134-0011 "BOY" emphasis; s140-0106/0110 "Ears less keen than mine..."; s146-0222/0882 "Asuka Main Gate -- After School"; s134-0258
- [ ] s166-0121 "Kita Ward -- Kisaragi Antiques"; s160-0218 "Why didn't you say so?!"; s158-0273 "What impure souls."; s166-0805; s152-0135
- [ ] s174-0032, s174-0073 "high-school idol", s178-0114, s178-0276, s210-0015, s210-0082, s210-0039
- [ ] Garbled-JP lines (game data, never fixed in Japanese): s040-0677 `ドイン（京一・怒・夏）`, s046-0353 `尅I択`, s074-1583 `美里 ]`, s090-0115, s170-0745, s032-0576, s044-1353, s154-1463, s160-0778, s174-0297, s172-0125: check whether any shows in game (warp `--at`)

## Untranslated player-visible text carried past phase 6
- [ ] Synopsis (22 entries; PS1 English in S0x_A.json; vertical display, see status "Waiting on the user")
- [ ] Oboro Kitan music-player titles: not extracted yet

## Chat / combo tables (2026-12-01, translator UNSUREs; tabletl.py batches)
- [ ] combo 1451 大宇宙の名の下に = "In the name of the great universe": glossary has 大宇宙 = Oozora (sentai name); pick one
- [ ] combo 0635/0636 repeat 陰陽師の兄ちゃん in Urami's cut-in (JP copy-paste?)
- [ ] chat choices cut to 7 cells: 015:c2, 029:c2, 060:c2, 062:c2, 117:c0, 137:c2, 141:c1, 181:c2, 201:c2; chat 087:c0 vs m1 order looks swapped in the JP
- [ ] D9 cuts: 189 chat messages condensed from the PS1 English to 3 rows (tools/tmtables.py; work/tl/tables_todo.json): try a 4th row / second page in the chat engine before release, else tick as ruled
- [ ] D8/D9: 35 staff-roll names shortened to initial + family name (gfx/h_staff.json): fit full names (wider OBJ cells, narrower face)
- [ ] chat 213:m2 自信 pun; 230:m0 "Iwayama-sensei" (JP: 先生); 092:m0/m1, 106:m3 Urami lines shortened
