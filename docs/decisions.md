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
| D6 | 2026-10-07 | Font approach | A native half-width ASCII, B digraph font, C VWF | Try in order A -> B -> C. A failed (the renderer uses a fixed 12 px pitch); B in use: digraph glyphs, 2 letters per cell. |
| D7 | 2026-10-20 | Address terms | English, romaji | Anime-fansub style: romaji address terms (nee-chan, onee-san, onii-chan, -chan, Senpai, sensei, Transfer-kun); family nouns stay English. Details in `glossary.md` notes. |
| D8 | - | Credits | stay Japanese, translate | Not asked yet (45 staff-roll names now shortened to initial + family name; see `docs/status.md`). |
| D9 | - | Abbreviations | engine work first (default), abbreviate | Not asked yet. |
| D10 | - | Graphics text left in Japanese | none (default), list | Not asked yet; candidates in `docs/status.md`. |
