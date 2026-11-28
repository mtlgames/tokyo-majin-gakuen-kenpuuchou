# Oboro Kitan: NDS scripts vs the PS1 disc

The PS1 fan disc Oboro Kitan (SLPS-02015) has an English translation, v1.0, in the sister repo
`H:\translation\tokyo-majin-gakuen-oboro-kitan-en` (`script/ja|en/S27_1..S36_3.json`, id -> English, the same
`{pr..}` name tokens). Its episodes sit inside this ROM. Compared 2026-11-28 line by line (difflib on
normalised Japanese: ruby, `・・・`/`…`, dashes, name tokens and NDS `wc`/`_` codes stripped). **verified** (text compare;
the cut lines were also searched as cp932 in every main.pak leaf, with no match).

| PS1 | NDS | | PS1 | NDS | | PS1 | NDS |
|---|---|---|---|---|---|---|---|
| S27_1 | s146 | | S29_3 | s162 | | S33_1 | s178 |
| S27_2 | s148 | | S30_1 | s164 | | S33_2 | s180 |
| S27_3 | s150 | | S30_2 | s166 | | S34_1 | s142 |
| S27_4 | s152 | | S30_3 | s168 | | S34_2 | s144 |
| S28_1 | s154 (≈ s002) | | S31_1 | s170 | | S35_1..11 | s182..s202 (even) |
| S28_2 | s156 | | S31_2 | s172 | | S36_1..3 | s204, s206, s208 |
| S29_1 | s158 | | S32_1 | s174 | | | |
| S29_2 | s160 | | S32_2 | s176 | | | |

- **Same content.** Of about 11.5k lines, 10.2k are identical and 1.1k are identical but in another branch order.
  ~300 differ only by NDS copy edits: emphasis dots (`あ・い・つ・`), `♀` before Maria's lines in s178, 子供→子ども,
  看護婦→看護師, kana/kanji and punctuation changes, ruby moved or added (`六拾万八千円《608000》`).
- **Wording changes that affect the English** (NDS id): s158-0263/0264 drop 様/さん after the player name;
  s170-0233 `{N}たち` → `ダーリンたち` (Takamizawa); s160-0556 危険性 → 可能性; s174-0382 結束 → 約束;
  s158-0273 不粋 → 不純; s158-0257 影 → 陰; s180-0143 おいで → おいて (probably an NDS typo). The s146 opening
  (Higa/Satomi meeting, s146-0040..0230) is reordered and partly rewritten.
- **Cut from the NDS:** S27_1-0527 and 0631-0659 (Satomi stops girls beating a boy; Higa and the hero carry him
  to the nurse's office), S27_1-0723-0739 (after-school talk, the café, the homework), S29_3-0183-0383 (the Cosmo
  Rangers' communicators ring: Ryu, Fuyou and Alan coda; s162 ends at Fuyou's 嬉しゅう御座います), the caption
  S32_1-0371 新宿区｜｜｜花園神社.
- **NDS-only, not dialogue:** s146-0471..0473 are developer notes (攻略本 branch-flag checks), and the last row of
  s142, s154, s160, s162, s170, s172, s174, s206, s208 is leftover bytes after the script end (`ｗ`, `違い`, ...).
  Leave them untranslated.
- **English already shared:** s002/s004 (prologue) repeat S28_1/S28_2. Of 1233 shared lines, 1110 have the same
  English. The rest differ in style only (NDS shortened for the 2-row box), apart from these terms: Occult Research
  Society / Occult Club (NDS) vs Occult Club / Reiken (PS1), "Magami's Arsene Lupin" vs "Phantom Thief Lupin".
