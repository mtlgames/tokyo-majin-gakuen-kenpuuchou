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
  - PAK header `flags & 0x10` marks the compact form:
    - `u16 data_start` at 0x0C.
    - Entries start at 0x0E. Each is 7 bytes: `u8 flag`, `u32 name_hash`, `u16 end_offset`.
    - A file that grows past 0xFFFF inside a compact PAK cannot be stored.
  - Verified on the whole archive: 19,597 PAKs and 61,397 leaves, with every offset in range.
    - Every leaf starts 4-byte aligned.
    - `flag == 1` always means LZ11.
  - Graphics are standard Nitro formats (NCGR/NCLR/NCER/NANR).
- **Scenario scripts** are PAK `(1,10)`, the leaves without NUL bytes (106 files, about 4 MB, LZ11; matches the Korean notes).
  - Plain-text script with CRLF lines. ASCII lines are commands (`ef01x+000…`, `w90`, `si0se001`). `/N` lines are labels; text after the number is a developer comment.
  - Dialogue: `[ speaker ]row1r` then `<full-width-space indent>row2wc`.
    - A row ending in `r` continues on the next line.
    - A message ends with `wc`, `wc_` or `wNc`.
    - 1–2 rows per message (3 is rare). Rows are up to about 21 full-width columns, including the inline speaker tag. The indent equals the tag's width.
  - Narration: a line starting with a Shift-JIS character and no tag. Location captions: `fi<text>foc`.
  - Inline codes inside text:
    - `l<base>(<reading>)`: ruby (furigana).
    - `pm` and `pn`: protagonist family and given name. `pa`: nickname.
    - `prNN`: a character-name variable.
    - **Lowercase ASCII inside a text line is always a code**, so English cannot be stored as plain ASCII.
  - Totals: about 39k dialogue lines plus 21k continuation lines.
  - Leaf `(1,10,0)` is a debug file. Leaf `(1,10,2)` (1,504 messages) opens with the intro movie and the opening fight, so it is the presumed prologue.
  - The odd-numbered leaves are compiled flow bytecode keyed by label number, not by text byte offset. Editing text is expected not to break them, provided labels are kept.
- **Schedule chatter:** `0/3/14/*` (302 small files). It uses `【名前】` tags and CRLF. Not part of the slice.
- **Fonts:** 55 standard `NFTR` fonts plus one in arm9. The dialogue-size fonts are 12×12 (or 12×14), 2bpp, Shift-JIS encoded, and carry a per-glyph width table.
  - They are **subsetted**: 1,122–6,293 glyphs, with almost no Latin letters.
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
  - Changed leaves keep their original flag and are padded to 4 bytes.
  - `flag 1` leaves are re-stored as literal-only LZ11: valid LZ11 and trivial to write, about 12.5% larger than raw. The ROM has about 11 MB free.
  - Write a real LZ11 matcher only if space runs out.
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

Single-byte ASCII is ruled out, because lowercase ASCII inside a text line is a control code. English is stored as double-byte codes and drawn from added glyphs. Try these in order and stop at the first that works:

- **A. Add Latin glyphs to the NFTR fonts.**
  - Map ASCII 0x20–0x7E to custom codes `0x8540`+, a block unused in cp932.
  - Add proportional glyphs with their own advance widths to every dialogue-size NFTR (cell width 12, at least 1,000 glyphs).
  - If the renderer honors NFTR advance widths, this is real variable-width text with no assembly.
  - Glyphs come from `font/latin.txt` (ASCII-art glyphs, hand-editable), generated once from a TTF.
- **B. Digraph glyphs.** If the renderer ignores advance widths (monospace 12 px), add 2-letter glyphs instead.
- **C. armips VWF.** Patch the renderer in arm9.

The slice's font spike decides between them. If A fails, stop and write a follow-up plan for B or C.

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

## Spike result (2026-10-08)

Tested in DeSmuME. The `--play-movie` input script reaches the first dialogue at about 100 s; window screenshots taken from that run.

- The game boots after the CMAP fix. The engine stops at the first CMAP block whose range holds a code, so new codes must be merged into the block that owns them.
- The opening dialogue font is `(2,14,1)`, inside a compact PAK. It is patched using the real LZ11 compressor.
- The engine renders the speaker tag `[ name ]` as `【name】`.
- **Path A fails.** The dialogue renderer uses a fixed 12 px pitch and ignores NFTR advance widths. It centers each glyph in its 12 px cell using the glyph width.
- Fixed: space and `_` both mapped to U+FF3F. `_` is now unsupported.
- Next: path B (digraph glyphs) or path C (armips VWF). This needs the user's decision and a follow-up plan.

### Path B result (2026-10-08)

- Digraph glyphs work: letters at a 6 px pitch, no overflow, row 2 aligned under row 1. Checked in DeSmuME (automated movie with touch-to-advance).
- Letter source: X11 misc-fixed 6x12 (public domain). Pairs take code points from the JIS level-2 kanji block, skipping codes any font already maps.
- `MAX_ROWS = 2`: the box shows 2 rows, and a 3rd row scrolls the first one away.
- Cosmetic: an odd-length speaker name shows a padding space before `】`.
