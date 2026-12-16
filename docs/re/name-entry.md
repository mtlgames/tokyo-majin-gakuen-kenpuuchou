# Player profile entry (name, reading, nickname, birthplace, birthday, blood type)

Found 2026-10-16. Addresses are ARM9 RAM (arm9.bin loads at 0x02000000, no overlays).

## Flow
New Game -> opening -> script profile prompts (`on/or/oa/op/ob` in the flow bytecode; `tools/debug/warp.py`
turns them into no-ops, so warp runs never show these screens):
1. Name: 苗字 (surname) + 名前 (given), 3 cells each. Tabs 漢字 / ひらがな / カタカナ / 英数記号 / 終了.
   START -> confirm box これでいいですか？ はい/いいえ (いいえ preselected: START, LEFT, A confirms).
2. Reading of both names in hiragana, 6 cells each (same keyboard, kana-only tabs).
3. Nickname あだ名, 6 cells (default ひーちゃん).
4. Birthplace 出身地, birthday 誕生月/誕生日, blood type 血液型 (tabs seen in 001/001 sprite cells; screens not toured yet).

States: `work/states/name_entry.dst` (name screen), `after_name.dst` (reading screen), `after_name2.dst`
(back in dialogue), `after_nick.dst` (after the nickname).

## Storage
- Defaults: arm9 data 0x02170D70, 8-byte slots: 緋勇 / 龍麻 / ひゆう / たつま, then 0x02170D90 ひーちゃん (12).
  Copied by strcpy (0x02003ACC) at 0x0205CA30.. via the literal table 0x0205CB68.
- Live profile in the save struct, base 0x02188614 (literal used ~400 times):
  | field | offset | address | size |
  |---|---|---|---|
  | surname | +0x33E1 | 0x0218B9F5 | 7 |
  | given name | +0x33E8 | 0x0218B9FC | 7 |
  | surname reading | +0x33EF | 0x0218BA03 | 13 |
  | given reading | +0x33FC | 0x0218BA10 | 13 |
  | nickname | +0x3409 | 0x0218BA1D | 13 |
  | (next field) | +0x3416 | 0x0218BA2A | ? |
  Sizes are from the save serializer 0x0205E538 (strncpy 0x02003B94 with 7, 7, 13, 13, 13) and the loader 0x0205EB5C.
  So a kanji-name field holds at most 3 two-byte codes; a reading/nickname field 6.
- Strings are Shift-JIS. Text drawing converts SJIS -> UTF-16 with 0x0201A848 (wrapper 0x0209D200) through the
  full cp932 table, so any two-byte code the fonts map (including our letter-pair codes) prints.

## Dialogue tokens
Script text parser 0x0209AA80.., code `p` + letter (0x0209AAF8):
- `pm` (0x0209AB44): surname, pointer in `sl` (literal 0x0209B6D4 = 0x0218B9F5)
- `pn` (0x0209ABC8): given name, `r4` = literal 0x0209B6D8 = 0x0218B9FC
- `pa` (0x0209AC4C): nickname, `r5` = literal 0x0209B6DC = 0x0218BA1D
- `prNN` (0x0209ACD0): cast names.

Other literals pointing at the profile fields (candidates for repointing; each needs a check of what it draws):
surname 0x0206B478 0x0207ABE0 0x0209B6D4 0x020AF7A0 0x020B2A2C 0x020E40AC 0x020E5D1C 0x020EA644 0x021205C4
0x02120648 0x0214D9CC; given 0x0206B47C 0x0207ABE8 0x0209B6D8 0x020B2A30 0x020E40B0 0x020E5D20 0x020EA648
0x021205C0 0x02120644 0x0214D9C4; readings 0x020B2A34/38 0x020E919C/A0 0x020E9E54/58 0x021205C8/CC
0x0212064C/50; nickname 0x0206B484 0x0207ABF0 0x0209B6DC 0x020EC938 0x020EE38C 0x021205D0 0x02120654.
Full-name display (surname+given+nick+0x3416 concatenated, font 0xF): 0x02060638.
0x021205C0.. / 0x02120644.. hold all five fields: likely the entry screen itself.

## Constraint for English
Letter-pair glyphs pack 2 letters per 2-byte code, so a 7-byte kanji field fits 6 letters ("Hiyuu" yes,
"Tatsuma" = 4 pairs no). The 13-byte reading fields fit 12 letters.

## Entry screen internals (reading screen; the name screen uses the same object layout)
- Entry object (heap, e.g. 0x023975E4 in `after_name.dst`): +0x30 cursor (0..len1+len2+1 across both fields),
  +0x31/+0x32 field lengths, +0x38 field 1 (7 x UTF-16, U+3000 = empty cell), +0x46 field 2, +0x54 one-char key
  buffer, +0x58 keyboard grid (rows of 12 UTF-16), +0x18/+0x1C grid cursor x/y (20.12 fixed point).
- Insert: 0x020E9CC0 (grid char -> field[cursor], `strh` at 0x020E9D10 / 0x020E9D50), then cursor++ at
  0x020E9D70 and redraw flags 0x12.
- Backspace: 0x020E9EA8 (U+3000 at the cursor cell, cursor--).
- Confirm: 0x020E9DB8: wcstombs (0x0209D198) each field to a 13-byte stack buffer, strcpy to the profile field.
  Name screen confirm: strcpy callers 0x020E5CB8 / 0x020E5CE0.
- Name screen (different object layout): fields at +0xB4 and +0xBC, 4 x UTF-16 each (3 cells + 0); confirm
  0x020E5C80 converts them into a 7-byte stack buffer. Widening to 6 cells means moving these buffers.
- Nickname screen: one 6-cell field with full-size (12 px) boxes; the closest existing layout to what English needs.
- Reading screen init 0x020EA130: field lengths come from the kanji name length (2 bytes -> 3 cells, 4 -> 5);
  box sprites are animation frames set via 0x020400E4.
- The reading boxes use a small (~8 px) font: too small for letter pairs. English names must be typed on the
  name screen.
- Keyboard pages are data: `001/008/022` (kanji-mode kana), `023`/`024` (hiragana), `025` (katakana),
  `026` (alphanumeric): Shift-JIS rows, U+3000 gaps.
- Hook code space (fixed 2026-11-15): **not ITCM.** ITCM 0x01FF8920.. is the OS ITCM arena, which the ending movie
  (Mobiclip `.mods`) fills; the hook blob that sat there was overwritten and the game crashed right after the
  credits. The blob ("ITCM block" below, name kept) is now its own autoload block at 0x0218E880 (the old main arena
  start); the main arena-lo literal 0x020165FC is raised by a fixed 0xA000 (`namehack.BLOB_RESERVE`), so heap
  addresses are the original + 0xA000. Check with `tools/debug/itcm_dump.lua`.
  arm9 is uncompressed (module params at file 0xBA0; autoload list 0x02179580).

## Implemented (tools/namehack.py, 2026-10-16)
Working in a cold-boot run: name prompt -> surname screen (pre-filled "Hiyuu"), reading prompt -> given-name
screen ("Tatsuma"), nickname screen ("Hi-chan"); typing "Kyouichi" packs to `Ky ou ic hi`, dialogue prints
"Kyouichi-kun". Pieces:
- All three prompts run the nickname screen (6 cells, 12-px boxes). Manager branch entries 0x0206D888 / 0x0206DA0C /
  0x0206DAE4 set an ITCM `target` (13-byte surname / given / nickname field); the reading request jumps into the
  name branch (the reading branch passes the nickname init its name banner object and the game crashes).
- Pre-fill (0x020EF144) converts *target to the field, sets mode 3 and puts the cursor after the last cell.
  Confirm (0x020EC354, 0x020EE348) writes *target.
- Keyboard pages 001/008/023, 025, 026 (hiragana, katakana, alphanumeric tabs): one page, Ａ-Ｚ rows then ａ-ｚ
  rows, ・ (space) and －; only the alphanumeric tab is labelled (A-Z), the others blank (D42, 2026-12-15; was
  4 x "A-Z" with automatic capitals). Mode 0 (kanji picker) is never entered.
- `norm` (every frame, via the is-done wrapper) folds typed letters into pair cells, keeping each key's case (all
  55 x 56 pairs are typeable and pinned in font/name_pairs.json), and squeezes out empty cells; `del_hook` (backspace body 0x020EE460) removes one letter.
- No letter pair has a font glyph (since 2026-10-16, second session): `find_hook` on NNS_G2dFontFindGlyphIndex
  (0x0201060C) binary-searches every pair code (`pair_tables`) and draws the pair into the next of 64 rotating
  blank scratch glyphs of that font, turned 90 degrees when CGLP flags bit 0 is set (caption font (1,8,17), also
  (0,26,24)). Fonts in RAM crashed the game when they grew: ~1,080 name pairs at New Game (the dialogue font
  (1,8,12) is resident), later 50 system-dialog pairs. Each font now grows by 64 glyphs (~2.8 KB) instead of one
  glyph per pair. Checked from cold boot: name screen, s002 dialogue tour, vertical caption.
- `{pm}` / `{pn}` and 7 other name readers point at the 13-byte fields. ITCM block: ~24.8 KB of 30 KB free.
- Savestates keep the old code in RAM: test hacks from a cold boot.
- Sprites (`tools/redraw.py`, 2026-10-16): help bars 077/081/085 (Delete Cancel OK Tab End), confirm box 089
  (Is this OK? Yes No), tabs 099/103 (A-Z x4, End, Home, Month, Day, Blood, Yes, No). Field label 069 #1 is
  "Nick" in the ROM; `label` (namehack, every frame) copies Last / First / Nick tiles for the current `target`
  to OBJ VRAM 0x06409400, only while that slot holds one of the three. No call sets the label's cell (the NANR
  is a one-frame dummy), so the label is swapped in VRAM instead. Checked in cold-boot shots on all three screens.
- QA: right after the names, Maria's lines end in an R icon and ignore A/touch (also in the Japanese game);
  mash R (`--mash-key r`) to reach the nickname screen. States: `m14_sur.dst`, `m14_after_names.dst`.

- Birthplace (`tools/birthplace.py`, 2026-10-16): grid page (1,8,72) and arm9 table 0x02167398 in English,
  default literals 0x020E1E98.. = Tokyo, form label "Home". The screen stores grid cells 5*col..+3 (leading `~`
  dropped) at SAVE+0x3416; 0x02060A84 memcmp(9)s it against the table for the stat bonus, so entries are
  <= 4 codes; six 9-letter names use a condensed shi/chi cell. Checked in game: Fukushima, Kagoshima, Mie,
  Yamaguchi store bytes equal to their own table record. Value box draws cells 14 px apart (font spacing 2;
  the spacing arg is unsigned, -2 broke it), so "Ka go shi ma" shows small gaps.
- Grid columns (2026-12-15): each row is one proportional string (cell = advance + 2 px, `~` 6 px), so English
  columns drifted off the highlight boxes (x 60*col..+53). D44: left-aligned. Entries have no leading `~` (short
  names end in blank pairs; table records follow), and the unstored 5th cell of each column is a blank spacer
  (`birthplace.SPACERS`, 0-8 px font cells, CWDH advance only; 6 px = `~`) putting first ink at x 63/122/181
  (column 0: 2). First ink sits 6 px after an entry's pen (fit to a shot). The screen default (0x020E1C68) now
  stores 4 codes from two literal words (2 per word). Scratch glyph codes now skip `glyphs.TAKEN` (they had
  landed on the spacers). Checked in game: work/qa/bpgrid/after_left.png; SAVE+0x3416 after default Tokyo and a
  picked Gifu = their table records (work/qa/bpgrid/dump.lua). Saves from before D44 with a 2-3 cell pick no
  longer match (no bonus).
- Birthday line: `[mm] / [dd] Blood [type]`; Month/Day/Blood tabs; digits are the game's full-width ones.
- QA: after the nickname, R through the dialogue reaches the birthplace screen (A enters the grid, D-pad
  moves, A picks, LEFT+A = Yes); R again reaches the birthday screen. States `m15_bp.dst`, `m15_bd.dst`.

- Name markers (2026-10-16): the 7-byte kanji fields (SAVE+0x33E1/+0x33E8) feed 0x020B2838 (status
  0x0213D018, five 0x020B2AAC callers with 7-byte buffers incl. the save header 0x021885F8). Their New Game
  defaults (0x02170D70/78) are now one marker code each; `conv_hook` on the SJIS->UTF-16 converter 0x0201A848
  (7 callers, all with src len* = 0) swaps a marker for the 13-byte English field. Checked: a debug build whose
  surname default was the given-name marker prefilled "Tatsuma". Saves store the marker codes, so since 2026-10-24
  they are fixed (噐 / 營, `namehack.MARKERS`) and reserved from the pair pool; before, they were the first free
  codes after the pairs and a build with new text blanked the player's name in older saves.
  Screens that centre a name pad it with leading U+3000 counted on the marker as one cell (the party-screen
  popup builds "　<marker>" for a 3-cell area); conv_hook drops (k-1)//2 of those before a k-cell name when
  only spaces precede it. Name slots padded with U+3000 (party cards: 3-cell slots, 0x020CE464) lose up to k-1
  of the spaces after the name (one is kept), so the next column stays put.
- Honorific forms ({prNN}: 26 characters x 4 affinity levels, sprintf'd by 0x0207A0EC from 46 format strings
  at 0x02171A34..): now from the marker fields, with ASCII formats in ITCM ("%s\x7f-kun", "\x7fSenpai"...).
  After 0x7f, conv_hook folds ASCII letters into pair codes together with a half-filled last name cell, so
  {pr26} shows "Hiyuu-kun" with no gap (checked in the s002-1480 warp tour). Game text uses ASCII letters as
  control codes, so folding without the 0x7f start byte froze the game after New Game.
  Builder layout: one 0x3C-byte record per character NN (= {prNN}), 2-4 13-byte forms (sprintf of surname 0x0218B9F5,
  given 0x0218B9FC or nickname 0x0218BA1D) then 4 affinity thresholds (u16 at +0x34). Wrapping (2026-12-16) reserves
  each token's longest form with an 8-letter name (glyphs.PR_LETTERS; was 7 cells for every token), the same
  8-letter cap {pm}/{pn} assume: names of 9-12 letters can overflow a full row (not tested).

Still to do: see the status screen and save list in game (needs a save past the prologue); the save list
expands markers with the loaded profile's name, not the save's own. Full name 0x0206066C not checked.

Half cells (2026-10-20): an odd name or odd text segment ends on a BLANK-half cell (BLANK = glyphs.PAD, U+2002;
dialogue used to pad with a real space). `find_hook` sets that scratch glyph's CWDH advance to 6 (else 12), which
NNS DrawString (0x02011F70, instant draw after a tap) steps by; the typewriter places character `col` at
`col * 12` (0x0209E11C row 1 buffer box+0x2E, 0x0209E360 row 2 buffer box+0x88), now `tw_x1`/`tw_x2` = the sum
of advances before it. Row 2's indent under an odd speaker tag ends with a ' '+PAD cell (scenario.encode).
Checked in warp tours: "Hey, Hiyuu!", "Hiyuu-kun moved", "Ooh, Hi-chan, huh?", row 2 aligned, typewriter and
instant draw alike.

## Plan (option A)
1. Names live in the 13-byte reading fields (12 letters as 6 pair codes); repoint `{pm}`/`{pn}` and the other
   surname/given-name readers listed above to them; the name screen also writes a 3-code copy to the 7-byte
   fields for anything not repointed.
2. Name screen: 6 cells per field (12 letters), English keyboard on every tab, auto capitals (word start and after
   a space; lowercase after `-` or `'`). Each key inserts a "letter + blank" pair glyph; an ITCM hook merges it
   into the previous cell when that holds one letter, and backspace splits it again.
3. Pair codes: one lookup table (first char x second char -> code) built by `glyphs.pair_code`, so names share
   codes with dialogue; about 1,700 name pairs; all text fonts get the glyphs through `font.patch_all`.
4. Skip the reading prompt (`or`) in the scenario build; nickname screen gets the same keyboard (12 letters).
5. Defaults "Hiyuu" / "Tatsuma" / "Hi-chan" written as pair codes (relocate the default-string literals at
   0x0205CB68).
6. Redraw the profile-form, tab, help-bar and confirm sprites (001/001 069-103); translate the prefecture list
   and the birthday/blood-type screen.
