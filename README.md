# Tokyo Majin Gakuen Kenpuuchou English translation

Unofficial English fan translation of **Tokyo Majin Gakuen Kenpuuchou** (東京魔人學園剣風帖; Nintendo DS, Marvelous
Entertainment, 2008, Japan only): the source text and tools that build the patch.

**Work in progress:** only the prologue (plus name entry, item cards, the encyclopedia and some picture text) is in
English so far; see `docs/status.md`.

**Just want to play?** Download the patch from [Releases](../../releases) and follow its README. This repository holds
no game data you can play; you need your own dump of the Japanese game.

**Found a bug?** [Report it](../../issues/new/choose): untranslated text, typos, overflow, crashes. Attaching a savestate
helps most.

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
git clone https://github.com/minhnhattonthat/tokyo-majin-gakuen-kenpuuchou
cd tokyo-majin-gakuen-kenpuuchou
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt   # .venv/bin/ on Linux/macOS
# copy your dump to: rom/Tokyo Majin Gakuen - Kenpuuchou (Japan).nds
#   (268,435,456 bytes, SHA-1 f1e62ff0ff4406d361f6856530f9f550bedcea20; the build refuses any other dump, see rom.sha1)
.venv/Scripts/python -X utf8 tools/build.py           # -> build/tmgk-en.nds + build/tmgk-en.xdelta
.venv/Scripts/python -X utf8 tools/check.py           # tests + text lint
```

## Support

If you enjoy this translation, you can support my work on Ko-fi:

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/minhnhattonthat)

## Licence

Tools and English translation: MIT. Fonts in `font/` keep their own licences (`docs/fonts.md`). The original Japanese
text in `script/ja/` is Marvelous Entertainment's and is included only so the translation can be checked against it.
Tokyo Majin Gakuen Kenpuuchou is (c) Marvelous Entertainment and its licensors; this project is not affiliated with them.
Do not share patched ROMs.

The translation was made with extensive AI assistance (Claude by Anthropic). Corrections are very welcome.
