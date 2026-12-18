# Tokyo Majin Gakuen Kenpuuchou English translation

Unofficial English fan translation of **Tokyo Majin Gakuen Kenpuuchou** (東京魔人學園剣風帖; Nintendo DS, Marvelous
Entertainment, 2008, Japan only): the source text and tools that build the patch.

**Just want to play?** Download the patch from [Releases](../../releases) and follow its README. This repository holds
no game data you can play and there are no pre-patched ROMs; you need your own dump of the Japanese game.

**Found a bug?** [Report it](../../issues/new/choose): untranslated text, typos, overflow, crashes. Attaching a save
file or savestate helps most.

## Screenshots

<p>
  <img src="docs/screenshots/01-dialogue.png" alt="Dialogue" width="49%">
  <img src="docs/screenshots/02-schedule.png" alt="Schedule" width="49%">
  <img src="docs/screenshots/03-battle.png" alt="Battle" width="49%">
  <img src="docs/screenshots/04-encyclopedia.png" alt="Encyclopedia" width="49%">
</p>

## Translation status

| Part | Status |
|---|---|
| Story dialogue, choices, chats, combo captions (59,112 scenario lines) | English |
| Menus, battle, items, techniques, encyclopedia, status screens | English |
| Name entry, profile, birthplace and birthday | English (two letters per cell) |
| Chapter cards, battle banners, terrain badges, signboards, newspaper masthead, staff rolls | English (redrawn graphics) |
| Opening and ending movie credits | English |
| Oboro Kitan side stories, quiz, music player | English; BGM track titles still Japanese |
| Voices, songs | Japanese audio (voice lines subtitled in the music player) |

Left as art: logos (朧綺譚 etc.), calligraphy, school name plates, dense print in pictures. Details: `docs/status.md`.

## Base ROM (No-Intro: Tokyo Majin Gakuen - Kenpuuchou (Japan))

| File | Size | CRC32 | MD5 | SHA-1 |
|---|---|---|---|---|
| `Tokyo Majin Gakuen - Kenpuuchou (Japan).nds` | 268,435,456 | `058BF870` | `c7698fb2d95069e873a802418555cbde` | `f1e62ff0ff4406d361f6856530f9f550bedcea20` |

The patched ROM's size, CRC32 and SHA-1 are in the release zip's README (filled in by `tools/release.py`).

## Playing

- Tested in DeSmuME (automated QA) and melonDS (playtests).
- Start from a cold boot. Savestates made with another build or the Japanese game show garbled text (the English
  letters are drawn by code loaded at boot); in-game save files carry over.
- Style: Japanese honorifics kept (-kun, -san, -sensei), given name first (Tatsuma Hiyuu).

## Known issues

- Text is drawn two letters per 12-px cell, so odd-length text pads its last cell with a 6-px space.
- Some chat messages are condensed to fit the 3-row chat window; some staff-roll names are shortened to an initial and
  family name where the name cell is fixed; a few long item and technique names use short forms in narrow fields.
- A `※` after the text in later scenes is in the Japanese game too.

## What's here

| Path | What it is |
|---|---|
| `script/` | Every text block: original Japanese (`script/ja/`) and English (`script/en/`, `bgtext.json`, `sysmsg_en.txt`). Translation fixes go here. |
| `glossary.md` | Binding speaker names, terms and style rules. |
| `gfx/`, `font/` | Graphics-text jobs; English letters (pixel art as text) and open fonts with their licences. |
| `tools/` | Python build chain: unpack, insert, font, graphics, lint, emulator debug tools. |
| `tests/` | Test scripts (ROM-dependent tests skip when the ROM is absent). |
| `docs/re/` | Reverse-engineering notes. |
| `docs/decisions.md`, `docs/status.md` | Rulings with their reasons; current progress and open bugs. |
| `docs/fonts.md` | Fonts used and their licences. |
| `AGENTS.md` | Instructions for coding agents (`CLAUDE.md` points to it). |

## Build your own patched ROM

Needs Python 3.12+, [xdelta3](https://github.com/jmacd/xdelta) on PATH, and your own dump of the Japanese game.

```sh
git clone https://github.com/mtlgames/tokyo-majin-gakuen-kenpuuchou
cd tokyo-majin-gakuen-kenpuuchou
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt   # .venv/bin/ on Linux/macOS
# copy your dump to: rom/Tokyo Majin Gakuen - Kenpuuchou (Japan).nds
#   (268,435,456 bytes, SHA-1 f1e62ff0ff4406d361f6856530f9f550bedcea20; the build refuses any other dump, see rom.sha1)
.venv/Scripts/python -X utf8 tools/build.py           # -> build/tmgk-en.nds + build/tmgk-en.xdelta
.venv/Scripts/python -X utf8 tools/check.py           # tests + text lint
.venv/Scripts/python -X utf8 tools/release.py --version 1.0   # gates + xdelta patch + zip in release/
```

## Credits

Translation, tools and hacking: mtlgames. The story English builds on the PS1 translation
([tokyo-majin-gakuen-kenpuuchou-psx](https://github.com/mtlgames/tokyo-majin-gakuen-kenpuuchou-psx)); terms shared with
[the Oboro Kitan PS1 translation](https://github.com/mtlgames/tokyo-majin-gakuen-oboro-kitan-en). Fonts and their
authors: `docs/fonts.md`.

## Support

If you enjoy this translation, you can support my work on Ko-fi:

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/minhnhattonthat)

## Licence

Tools and English translation: MIT. Fonts in `font/` keep their own licences (`docs/fonts.md`). The original Japanese
text in `script/ja/` is Marvelous Entertainment's and is included only so the translation can be checked against it.
Tokyo Majin Gakuen Kenpuuchou is (c) Marvelous Entertainment and its licensors; this project is not affiliated with them.
Do not share patched ROMs.

The translation was made with extensive AI assistance (Claude by Anthropic). Corrections are very welcome.
