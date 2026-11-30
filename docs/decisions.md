# Decisions

The user's rulings on scope, style and trade-offs, newest last. Read before asking the user anything; if a later
decision replaces one, mark the old one "replaced by D<n>" instead of deleting it. Binding term spellings live in
`glossary.md`; this file holds the why.

| # | Date | Question | Options offered | Decision and reason |
|---|---|---|---|---|
| D1 | 2026-10-07 | Target language | - | English. Don't assume Vietnamese from the username. |
| D2 | 2026-10-07 | How to translate | API script, in-session | Claude translates in-session (no API script); the user reviews. ~95k lines of script. |
| D3 | 2026-10-07 | Honorifics and name order | keep (-san), drop; JP or Western order | Keep the Japanese flavour: honorifics (-kun/-san/-senpai/-sensei), given name first (Tatsuma Hiyuu). |
| D4 | 2026-10-07 | Romanization source for names | official art, earlier patch, Hepburn | Anime romanization (Kyouichi, Daigo). Technique names romanized, English gloss where it helps. |
| D5 | 2026-10-07 | First milestone | - | Prologue vertical slice (s002), to de-risk PAK repack, script format and font before bulk work. Spec: `docs/superpowers/specs/2026-10-07-*`. |
| D6 | 2026-10-07 | Font approach | A native half-width ASCII, B digraph font, C VWF | Try in order A -> B -> C. A failed (the renderer uses a fixed 12 px pitch); B in use: digraph glyphs, 2 letters per cell (narrow letters packed tighter since D11). |
| D7 | 2026-10-20 | Address terms | English, romaji | Anime-fansub style: romaji address terms (nee-chan, onee-san, onii-chan, -chan, Senpai, sensei, Transfer-kun); family nouns stay English. Details in `glossary.md` notes. |
| D8 | - | Credits | stay Japanese, translate | Not asked yet (45 staff-roll names now shortened to initial + family name; see `docs/status.md`). |
| D9 | - | Abbreviations | engine work first (default), abbreviate | Not asked yet. |
| D10 | 2026-10-25 | Graphics text left in Japanese | none (default), list | None: translate the flaming battle banners (place, victory goal) "and those alike" too. |
| D11 | 2026-10-25 | Names too wide for small slots (unit list, party chip, item card at x 0) | 2 rows with a hyphen, narrower letters, 1 px shift | "Try both": narrower advance for narrow letters (i l I j . , : ; ' !, latin.txt) game-wide, and item names start 1 px in (hair-space lead). 2 rows impossible: rows are one font height. |
| D12 | 2026-10-25 | Boss/enemy map panel name (showed given name only) | given name, surname, full | Stay true to the original: the Japanese shows the full name, so "given surname" when it fits the panel, else the given name. |
| D13 | 2026-10-25 | Name order on status panel and save slots (surname first) | keep, given first | Consistent everywhere: given name first (as D3 and dialogue). |
| D14 | 2026-11-28 | Terms shared with the PS1 Oboro Kitan project (docs/re/oboro-psx.md) | Occult Research Society / Occult Club / Reiken; Arsene Lupin / Phantom Thief Lupin | Owner picked "Occult Research Society", then changed it to "Occult Research Club" (オカルト研究会; short form 霊研/オカルト研 = "Occult Club") and "Phantom Thief Lupin" (快盗ルパン). Applied in both repos. |
| D15 | 2026-11-29 | Width gate for combo captions + 52 arm9 leftovers (not seen in game yet) | cap at JP width and start phase 6; user sends a combo save; keep hunting | "Keep hunting": RE combo unlocks and arm9 string usage, measure all in game before phase 6. |
| D16 | 2026-11-29 | arm9 leftovers: width gate (in-place byte room = JP width +<=3 letters; 50 strings, ~15 never traced to a screen) | cap at JP width; keep hunting; relocate for room | Cap at JP width (uitext.patch_arm9 asserts it): no overflow possible, phase 6 can start. 2026-12-01: the cap applies to script/ja/arm9.json addresses only; the shop tabs (Equip/Items, checked in game 2026-10-24) and other measured ui.json arm9 strings keep their byte room. |
| D17 | 2026-12-01 | PS1 English (owner's per-game override: reuse the PS1 translation, translate only lines it lacks) runs past the 2-row box in ~3k messages | shorten to 2 rows; extra pages | Extra pages (skill default: engine work over cuts): scenario.encode closes every 2 rows with `wc` (timed `wNc` messages repeat their timer) and starts the next page with the same tag, up to 3 pages. The flow bytecode is keyed by label, so the added lines are safe; checked in game (warp s006: Sakuma's split line, scene runs on). tools/tm.py fills from the PS1 memories; tools/pages.py lists paged ids. |
| D18 | 2026-12-01 | Location captions over 14 cells (89 PS1 forms; the caption sprite is 168 px of OBJ chars) | widen the sprite; shorten | Shorten (work done in script/en; e.g. "Shinjuku Ward -- Central Park" -> "Shinjuku -- Central Park"): the ward drops first, then "Academy"/"Central". |
| D19 | 2026-12-01 | `♀` narration (552 lines: s032, s034, s138, s140, s178, s182, s202) | - | `♀` is a no-width control that opens boxless narration; the Japanese centres rows with full-width spaces. English: script/en has no `♀`; scenario.encode adds it per page and centres each row (wrap 18 cells, centre in 20). Checked in game (warp s138). |
