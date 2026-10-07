# Tokyo Majin Gakuen Kenpuuchou (DS): English Translation, Vertical Slice Design

Date: 2026-10-07

## Goal

Make an English fan translation of 東京魔人學園剣風帖 (Nintendo DS, 2008, Marvelous, game code `YYMJ`).
This spec covers the first milestone only: the prologue, playable in English from start to finish. It exists to prove the full pipeline before any bulk translation starts.

## Decisions

| Topic | Decision |
|---|---|
| Target language | English |
| Who translates | LLM-first. Claude Code translates in-session. The user reviews and edits. |
| LLM execution | In Claude Code sessions, batched by scene. No API script. |
| First milestone | Vertical slice: the prologue, end to end |
| Style | Keep the Japanese flavor: given name first (Tatsuma Hiyuu), keep honorifics (-kun, -san, -senpai), anime-style romanization (Kyouichi, Daigo). Romanize technique names, with an English gloss where it helps. |
| Font strategy | Try in order: A, then B, then C (see Font) |

## Known facts (verified 2026-10-07)

- ROM: `rom/Tokyo Majin Gakuen - Kenpuuchou (Japan).nds`, 256 MiB, SHA-1 `f1e62ff0ff4406d361f6856530f9f550bedcea20`. The ROM is used about 255 MB of 256 MB.
- The NitroFS holds 4 files: `main.pak` (157 MB), `majin_kenpuu.mods` and `majin_oboro.mods` (Mobiclip video), and `sound_data.sdat`. The arm9 is 1.5 MB. There are no NitroFS overlays; ARM code blobs live inside `main.pak`.
- `main.pak` is a custom nested archive:
  - Header (0x10 bytes): `"PAK\0"`, `u16 flags`, `u16 count`, `u32 hash`, `u32 data_start`.
  - Entries start at 0x10. Each is 9 bytes: `u8 flag`, `u32 name_hash`, `u32 end_offset`.
    - `end_offset` is relative to the start of this PAK.
    - Entry *i* starts at the previous entry's end. Entry 0 starts at `data_start`.
  - Entry `flag == 1`: the payload is LZ11-compressed (first byte `0x11`).
  - PAK header `flags & 0x10`: the entry table is stored in a different (compressed) form. Not decoded yet. Those PAKs stay opaque blobs unless they turn out to hold text.
  - 22,823 leaves. Graphics are standard Nitro formats (NCGR/NCLR/NCER/NANR).
- Script text is Shift-JIS inside LZ11 leaves. The tag `【名前】` marks the speaker.
  - About 10k `京一` hits, mostly in subtree `0/3/14/*` (small files of about 400–500 bytes, likely schedule chatter).
  - Larger script files are in `0/17/*` and `0/26/*`.
  - arm9 holds a few name strings.
- From the Korean patch notes (github.com/aabb0423/TokyoMajinGakuen_Korean):
  - The script is about 88.7k scenario lines, 4.5k schedule lines and 1,275 choices.
  - Some script files have corrupted or duplicate data after the end marker. A naive parser drops lines; episode 5 lost 2,447.
  - Some UI boxes are fixed width (26 px).
  - Lots of text is drawn into graphics.
- No English patch exists, and no public format docs or tools were found.

## Architecture

```
rom/*.nds --ndspy--> main.pak --pak.py unpack--> work/pak/ (leaves + manifest.json)
                                                     |
                       script.py parse --> text/ja/<scene>.json  (id, speaker, ja, ctrl codes)
                                                     |  Claude Code in-session batches + glossary
                                                     v
                                           text/en/<scene>.json  (adds "en")
                                                     | validate.py (ctrl codes match, width fits)
                       script.py encode <------------+
                                |
work/pak/ --pak.py repack--> main.pak --ndspy--> out/*.nds --xdelta3--> out/patch.xdelta
```

Each unit is one file in `tools/`. All are Python 3.12 plus `ndspy`.

- **`pak.py`**: unpacks and repacks the nested PAKs.
  - `manifest.json` keeps entry order, hashes, flags and opaque blobs.
  - Untouched leaves are copied byte for byte, never recompressed.
  - Changed leaves are written uncompressed (`flag 0`).
  - Write an LZ11 compressor only if the engine rejects uncompressed leaves or the ROM runs out of space.
- **`script.py`**: parses a script leaf into lines and encodes it back.
  - Each line has: id, speaker, text, and control codes kept as inline tokens such as `{wait}` or `{br}`.
  - Bytes after the end marker are kept verbatim.
  - The format is reverse-engineered during step 2 of the slice.
- **`font.py`**: exists only if font path B or C is needed.
- **`validate.py`**:
  - Each line's EN control-code tokens match its JA tokens.
  - Each rendered line fits its box width.
  - Glossary terms are used consistently.
- **`build.py`**: one command takes the ROM to the patched ROM and then to the xdelta.
- **`glossary.json`**: maps JA to EN for names, techniques, places, the 8 emotions and items. It also records the honorifics policy.
- **Text files:** `text/ja/*.json` holds the extracted source. `text/en/*.json` holds the translations. Both are committed.

Not committed (`.gitignore`): `rom/`, `work/`, `out/`, `*.nds`, `*.pak`.

## Font

The game's font is full-width Japanese. Try these in order and stop at the first that looks acceptable:

- **A. Native half-width ASCII.** Put single-byte ASCII into a line. If the engine renders it at half width, encode English directly. No font work.
- **B. Digraph font.** Redraw unused kanji slots as 2-letter glyphs (6 px per letter). The encoder maps English to pair codes, and `font.py` generates the glyphs. No assembly needed.
- **C. Variable-width font.** An armips patch to the arm9 text renderer so each glyph advances by its own width. Only if B looks bad or wastes too much space.

## Vertical slice steps

1. **PAK round-trip.**
   - Unpack then repack gives a byte-identical `main.pak`.
   - The ROM rebuilt with ndspy boots in melonDS.
2. **Prologue scripts.**
   - Find the opening scene's leaves by their first line of text.
   - Decode the control codes (speaker, line break, wait, emotion prompt, choices) and the end marker.
   - `script.py` round-trips every script leaf byte for byte.
3. **Insertion smoke test.** Replace one prologue line with longer Japanese, rebuild and boot. This proves that uncompressed leaves and recomputed offsets work.
4. **Font test.** Insert `Hello, Tatsuma.` and decide A, B or C, then implement the chosen path.
5. **Glossary v0.** Main cast, the school, prologue locations, the 8 emotions.
6. **Translate the prologue.** In-session, batched by scene, then run `validate.py`.
7. **Build and playtest.** The user plays the prologue in melonDS and reports overflow, bad line breaks or crashes, with screenshots where possible.

## Done criteria

- All prologue dialogue, speaker names and choices show in English.
- No crash and no text-box overflow from New Game to the end of the prologue.
- Menus and text drawn into images stay Japanese for now.
- `python tools/build.py` makes the patched ROM and `out/patch.xdelta` from a clean ROM.

## Testing

Plain `assert` scripts, no framework:

- `pak.py` round-trip on the whole archive gives identical bytes.
- `script.py` round-trip on every script leaf gives identical bytes.
- `validate.py` runs on every `text/en` file before each build.
- Playtest in melonDS is the final check. Claude cannot see the emulator, so the user plays.

## Tools to install

- `ndspy` in a project venv.
- melonDS, via scoop or a download.
- armips, only for font path C.
- NitroPaint, later, for the graphics phase.

## Out of scope (later specs)

1. Remaining episodes.
2. Oboro Kitan (外伝) content.
3. Menus, items, skills, glossary screens.
4. Text drawn into images: location titles, banners, item cards, 魔人新聞.
5. Video subtitles.
6. Release packaging.

Each gets its own spec and plan once the slice proves the pipeline.
