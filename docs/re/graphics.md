# Graphics-text survey

Survey 2026-10-16 (none was done before; the vertical-slice spec deferred menus and graphics). Sources:
- Static: every NCER cell in `main.pak`, rendered with `tools/debug/cellsheet.py` (4,293 cells) and read page by
  page. Sheets: `work/qa/gfx/cells2/*.png` (regenerate: see below).
- In game: cold boot -> title -> New Game -> all five profile screens -> prologue tour
  (`work/states/*.dst`, `work/qa/gfx/*`). The debug warp no-ops the profile prompts, which is why the name entry
  was never seen before.

Regenerate the sheets: `.venv/Scripts/python -X utf8 tools/debug/cellsheet.py work/leaves/000/006 OUT.png`
after dumping the PAK leaves to `work/leaves/` (decompressed, `<pak path>/<index>.<ext>`).
Nitro formats: `tools/nitro.py` (NCGR tiled or linear, 4/8 bpp; NCER 1D/2D mapping; NCLR). Groups in a folder come
as ncer/ncgr/nclr or ncgr/ncer/nclr; `cellsheet.sets()` picks the neighbouring NCGR that fits the cell's tiles.

Not covered yet: BG-layer text (raw `.bin` tiles/maps, e.g. the opening red vertical narration, location
banners) and font-drawn menu text from data files (keyboard pages `001/008/022-026`, prefecture list); the
prologue tour (work/qa/gfx/tour5) is for those.

## Sprite text by screen (paths under work/leaves; `#n` = cell index)

| Screen | Where | Text (examples) | Cells |
|---|---|---|---|
| Title menu | 000/001/001, /005 (normal, selected) | 始めから 続きから データ初期化 朧綺譚 | 8 |
| Field command menu | 000/002/123, /127 | 編成 あらすじ セーブ ロード 戦闘開始 予定入力 コンフィグ 寄り道 ゲームを続ける 終了 状態/装備 如月骨董品店 旧校舎を脱出 地下に潜る | 28 |
| Formation / schedule | 000/004/013, 019, 154/006 | 編成 状態 戻る 予定 決定 地下; activity chips 部 勉 休 遊 話 未; help sentence | 27 |
| Newspaper viewer | 000/005/022, 026, 030, 034 | 新聞を見る 戻る, issues 壱…拾伍 (3 states), viewer controls | 58 |
| Kisaragi shop / equipment | 000/006/020, 039, 043, 047, 059, 073, 077, 081, 084, 088 | 28 filter tabs (装備 道具 + 26 names) x2 styles, buy/sell panels, shop strings, 如月骨董品店 | ~77 |
| Destination select | 000/007/007…159 | signboards 真神学園新聞部 / 如月骨董品店 / 真神学園旧校舎 (3 cells each, bright+dim), title logo pieces, 戻る, 移動先を選んでください | 27 |
| Status / equipment / techniques / chapter results | 000/008/* | 成長グラフ 装飾品をはずす 説明 装備説明 装備変更 方陣技 技一覧 取消し 決定; chapter results 第 話 やり直し 合計獲得金額 倒した数 倒れた回数; panels 属性 種別 使用 発動条件, 射界 弱点 耐性 | 37 |
| Save / load, chapter select | 000/009/010…286 | セーブ ロード, saving warning, overwrite dialog, 警告 はい いいえ, 剣風帖 plaque, 32 chapter cards (number + furigana + title baked into art, bright+dim) | 75 |
| Brush-stroke calligraphy | 000/010/014…183 | 57 stroke pieces assembled at run time; check in game what they spell | 57? |
| Viewing room (videos) | 000/011/012, 020, 024 | 真神學園視聴覚室; デモ有/無; デモ有無(朧綺譚タイトルでデモ再生) 再生 戻る; room names 3-C 生物室 講堂 音楽室 弓道場 旧校舎 オカルト研 職員室, 朧綺譚 logo | ~14 |
| Side stories (外伝) menu | 000/012/009, 013, 017, 021 | 秘剣行 血脈 真心 雨月 月下之花 厄日 痕 戻る, 龍之刻, 綺譚 ロード 戻る; chapter-title glyph sheet 021#0 | ~15 |
| Settings | 000/013/022, 027, 032 | 設定 戻る | 4 |
| Epilogue-flag screen (debug?) | 000/014/* | 29 vertical name plates, エピローグフラグ なし, 感情変更+ セーブ フラグ切替 | 33 |
| Staff roll | 000/016/003, 007, 011 | cast (character / voice actor), staff roles and names, songs, companies | 126 |
| Old school building (dungeon) | 000/017/* | 旧校舎 真旧校舎 螺旋洞 セーブ 戻る; dialogs; 【勝利条件】; 履歴表示; history screen | 17 |
| Music player | 000/018/017, 027, 037, 042 | 聴く 戻る; 自動演奏 演奏 再生 戻る 停止 | 9 |
| Unlock dialog, quiz grades | 000/019/003…015 | 講堂で閲覧できる画像が追加されました; 不可 可 優 | 4 |
| Gallery (auditorium) | 000/020/* | 戻る x2, 朧綺譚 logo (114); one vertical name plate per subfolder `132`-`166/002` (29 characters with romaji already on the plate, plus 鬼道編 / 東京魔人學園編 / 朧綺譚 chapter plates); text baked into CGs: graduation chalkboard (6 copies), festival stalls 氷 ソース, 商売繁盛 sign, magazine cover 150/078, Eri Amano's business card 159/086, 新聞 armband, title logo 162/234, letter 164/266, Ikebukuro Station signs, school plates, culture-festival notice 166/282. Each CG also has a thumbnail copy (45 cells, same text). Decide with the user which CG text is worth redrawing. | 83 + 45 thumbs |
| Viewer / fortune / quiz menus | 000/021, 022, 023 | 観る 占う 戻る; 第壱部〈陽〉 第弐部〈陰〉 総合之部〈櫻之杜〉; 問題 セーブ 戻る | 10 |
| Popup dialogs | 000/024/010…330 | dungeon multiplier popups (5), 37 方陣技 No.N「…」の発動条件を会得しました！, 19 警告 dialogs (shop, save, data link), はい いいえ | 65 |
| Sakura grove | 000/025/011 | 桜之杜 戻る | 2 |
| Save init / corrupt | 000/028/000 | データを初期化中です…, セーブデータが壊れていましたので… | 8 |
| Name plates, profile entry, config, ADV buttons, kana index | 001/001/* | 26 character name plates (041); bag-full dialogs (045); 日付が存在しません (061); profile form 苗字 名前 あだ名 出身地 月 日生まれ 型 (069); keyboard bars 削除 取消 決定 切替 終了 (077-085); これでいいですか？ (089); tabs 漢字 ひらがな カタカナ 英数記号 終了 出身地 誕生月 誕生日 血液型 はい いいえ (099, 103); config 決定 自動送り 取消 音声 自動メッセージ送り (111); 自動 ログ 戻る (115, 119); kana-row headers (139, 152); 選択 取消 (144). **Done:** 069 #1 label, 077-089, 099, 103 (`tools/redraw.py`, see name-entry.md) | 126 |
| Battle UI | 002/004/* | 残り, キャンセル, unit panel 射界 弱点 耐性, 20 terrain names, 戻る, victory 勝鬨之祝詠 + verse + 獲得金 報奨金 合計, 勝利條件達成!!, 鬪戦之間, stats 生命力 攻撃力 防御力 精神力, map banner 真神学園高校 体育館裏, 勝利条件 全ての敵を倒せ, 戦闘開始, 味方之行動 敵方之行動, 第 ターン, unit list tabs and help bars, 18 status labels x2, defeat 黄泉国行之詠 + verse | 82 |
| Battle menus | 002/009/* | キャンセル コンフィグ ギブアップ 操作説明 条件確認 やり直し 集合 ターン終了 ユニット一覧, 設定 戻る, キャラクターウインドウ 技ウインドウ キャラクターの状態, 決定, 【勝利条件】, 道具 方陣技 移動 状態 待機 技, 警告 はい いいえ | 69 |
| Event CGs | 000/026/* | pictures, no text | 0 |

About 900 cells in total (many are normal/selected pairs of the same label).

Recheck additions (correct tile pairing): 装備変更 button (000/008 000/041, 007/011, 3 styles); separate copies of
the old-school-building dialogs in 000/017/024 #0-2 (same text as 000/024 #270/#280/#285, separate graphics);
【勝利条件】 also in 000/017/044 and 002/009/004/005; 警告 battle frame 002/009/006/002; unit-list control strips
002/004/016/008 #0-1; quiz stamp 優 is 000/019/015 (011 = 可, 007 = 不可); activity chips are 000/004/019.
Pairing note: an NCER uses the NCGR right after it, else the one right before it (`cellsheet.sets`).

## Status 2026-10-16: sprite text redrawn
`gfx/*.json` (one spec per screen, applied by `tools/redraw.py` at build; `redraw.py SPEC OUT.png` previews
before/after of every cell in the touched files): ~700 cells. Checked in game: title menu, field command menu,
party screen buttons, battle start banner, battle command menu, Left counter, Warning titles, Yes/No.
Not redrawn (need art or a decision):
- Destination signboards 000/007/007-075: vertical calligraphy on photo art. Done 2026-12-01 by
  tools/signboards.py (3 stacked 64x64 cells per sign, own palette each; stacked 2x capitals).
- Done 2026-12-09 (D27): quiz grade seals 000/019/007, 011, 015 (不可 可 優) = F / C / A (tools/seals.py); activity
  chips 000/004/019 (13 px) = Cl St Re Pl Ta as the PS1.
- Vertical text: battle victory/defeat titles and verses, 鬪戦之間, map banners (002/004), status-panel 射界 /
  耐性 and the 強/弱 icons (000/008/006/105), epilogue and gallery name plates, chapter-title kanji sheet
  000/012/021.
- Kana index 001/001/139, 152 (kanji picker, unreachable in the English build); calligraphy strokes 000/010.
- Logos (title, 剣風帖 plaques, 朧綺譚), CGs and thumbnails.
- 12 terrain names in 16-px slots (002/004), battle list tabs 全て 仲間 敵.
Done 2026-10-20: emotion-input cubes (3D, bottom screen during choices) show icons instead of 愛 同 怒 悲 悩 冷 友 喜
(user ruling: icons). Faces are 16x16 2bpp textures (1, 9, 097-122, 1, 5 or 6), three copies each; tools/emotions.py
draws heart, rings, flame, drop, spiral, snowflake, two figures, smiley.
Turn counter 2/4/15 (第 #10, digits #0-9, ターン #11) reads "Turn 1": g_battle_ui.json `swap` puts the Turn
art in 第's cell (-10 px) and `move` shifts the digit cells 18 px right (NCER edits, redraw.py).
Known layout limits: status panel name order is surname first; staff roll uses
"G. Family" where a name doesn't fit the Japanese cell width; shop tabs hold ~5 letters.

## Font-drawn text outside the scenario scripts
Done: keyboard pages, birthplace grid (tools/birthplace.py), system dialogs (2,9,6,36) (tools/sysmsg.py,
script/sysmsg_en.txt). Letter pairs are drawn at run time (name-entry.md), so new text no longer grows the fonts.
Done 2026-10-21: encyclopedia (1,7,*), 276 articles + index lists (tools/encyclopedia.py, script/en/encyclopedia.json);
romaji kana tabs/row buttons 001/001/139, 152 (gfx/a_encyclopedia.json); since 2026-12-15 an English A-Z index (D45):
(1,7) is rebuilt with leaves named by hash (format in tools/encyclopedia.py). Opened from the cloud icon in the dialogue
touch menu (3D, invisible headless). Per-article max scroll is counted at run time; 80 rows tested.
Extracted 2026-11-28 (script/ja, roundtrip tests), not translated or inserted yet:
- combo cut-in captions (2,13,0): tools/combotext.py, 441 rows (combo.json); format in its docstring.
- chat (0,3,14,*): tools/chattext.py, 302 talks (chat.json).
- Old School cards (0,17,96), briefs (0,17,97), chapter synopses (0,26,25; drawn vertically): tools/fixedtext.py.
- choice words in the scenario flow bytecode (odd (1,10) leaves): tools/choicetext.py, 1275 in 66 flows
  (choices.json; 2026-11-29, verified by marker shot docs/boxes/choice.png). Quizzes s205-s209 hold ~370.
- arm9 strings 0x02170000-0x02179000 not handled elsewhere: tools/arm9text.py, 98 (arm9.json; +10 2026-11-29): Kitan hub
  greetings, save-data errors, Old School floor title, chapter names for save cards, quiz "第%s問".
- (0,18,*) is graphics, not voice captions.

## Full-screen pictures: chapter cards and transition screens (done 2026-10-21)
`tools/bgtext.py` + `script/bgtext.json` (English titles, poems, dates; the `ja` fields are the transcription).
Preview: `.venv/Scripts/python -X utf8 tools/bgtext.py` -> before/after sheets in work/qa/bgtext.
- Format: 256x192 8bpp linear = palette file (u32 count + BGR555) + 256x128 top + 256x64 bottom (12-byte
  headers). Script `bgNNNN` pictures sit in (1, 5, group) as triplets; `chNNNNN` images in (1, 6, group) with
  animation headers interleaved. bg14xx = (1,5,7) (opening feng-shui narration, 13 reveal stages).
- In-game chapter title cards: script `ch100NN` = (1, 6, 90) images 0-32 (colour 0 transparent, 16 reds):
  23 chapters, 7 side stories, final chapter, chapter 0, a second chapter-1 copy. Redrawn with TrueType fonts in font/
  (Anton / Liberation Sans Narrow Bold), mapped to each picture's own palette.
- Transition screens in (1, 5, 5/7/8/9/14): dates, times, "half a year later", Baudelaire verses (progressive
  reveals keep line positions), the opening narration, end-of-part card and credit pictures.
- Save/load chapter cards 000/009: tile sheets 023..275, two per slot (bright 23+8k, dim 27+8k;
  015/019 = blank plaque); the text band (cell y 46-95; the kanji header starts at ~47) is covered with palette colour 1 and relettered with font/latin.txt (`redraw` style `fill`).
Left as art: 鬼 seal (1,5,5/5, 6/0, 10/59), talisman CGs in (1,6,90), stroke-by-stroke 完 (1,6,90/313-349).
- Oboro combo cut-ins (found 2026-12-07 from the s206 bug): the PS1-style cut-in frames are (1, 5, 13) pictures
  with the caption baked in (white 248 letters, grey 128 shadow 1 px right/below, 【tag】 + rows at a 16 px pitch).
  The game alternates 3D between the screens (POWCNT swap every frame, display capture -> engine B bitmap OBJs),
  so the top screen is a 3D quad textured with the picture: no text, glyph lookups or BG/OBJ map to find. Its rows
  are the same combo table rows (2,13,0) the normal cut-ins draw as text. 23 pictures (13/19-46), mapped to their
  records in bgtext.json `captions`; `bgtext.caption_pic` fills the caption pixels from neighbours and draws the
  English rows of script/en/combo.json in font/latin.txt.
Surveyed 2026-12-07 for caption-coloured text (white/grey shadow pairs) over all 1085 (1,5,*) pictures: only the
23 cut-ins. Other text over bright pictures (other colours) not surveyed.

## Item cards (done 2026-10-21)
(1,3) items 0-147 and (1,4) items 148-282: 256x128 8bpp pictures (rows 0-75 show) + 32-colour palettes.
Name (with ruby) and description are baked in; the same Japanese is text in the item table (3,4,0) and in
(0,6,230,item,4). `tools/itemcards.py`: extract -> script/ja/items.json, English in script/en/items.json, `check`
lints widths (name up to the stats, description 4 rows of 202 px). Not checked in-game yet: the shop and
equipment screens need the field menu, which warp.py doesn't reach. The talisman art on 符 items keeps its kanji.
The text descriptions (0,6,230) are English (itemtext.py; 3-row versions in script/en/items_text.json), shown by
Status > Equip > Y (scene `equip`, 2026-11-15).

Done 2026-10-24:
- Goods cards (1,2): 54 pictures, same layout (card 0 blank), item-get popups for goods and the 15 newspapers;
  card -> goods record in `itemcards.GOODS_CARDS`. `<味方用>`/`<攻撃用>` and `効果力` sit at fixed spots (x 140-179,
  197-219) -> `<Ally>`/`<Enemy>` (record byte +48) and `Power`. Goods cards get their own plate (the equipment plate
  carries stat icons where goods cards have labels). The popup shows the card, not the text tables.
- Text tables (tools/itemtext.py): equipment names (3,4,0) (60-byte records, 22-byte name field = 10 pair cells);
  goods (3,6,0) (56-byte records, 171, 119 named) and descriptions (0,6,229,k,4) (122; nameless records 101/102 and
  a ダミー own descriptions too, so record -> k is `itemtext.goods_desc`, checked by content).
- Unit names (tools/charnames.py): (3,3,0) roster and (3,3,1) battle units, 93-byte records (+1 surname, +7 given,
  6 bytes each; +13/+19 readings; +25 nickname, 12 bytes). Names read live from ROM (not in the save). Fields over 6
  letters hold a marker that conv_hook looks up in an ITCM table (131 names, ~2 KB). The game puts a space between
  surname and given name in the full name.
