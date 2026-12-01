# Visual-QA reviewer brief - Tokyo Majin Gakuen Kenpuuchou (NDS)

You review sheets from a translated build's QA runs and give each one a verdict. Read-only on everything except
your one verdict file: no edits to the repo, no git, no subagents.

## Inputs (in your dispatch)
- A chunk file: one `id<TAB>path` line per sheet. Read every sheet in it; none may be skipped.
- Your verdict file (path in the dispatch).
- `glossary.md` (read in parts with offset/limit: whole reads of long files come back as a stub).
- Dialogue tour pages (`work/qa/tour/pages/sNNN-NN.png`): crops of the top-screen text box (256x46) with the caption
  column (x 216-256) beside it, labelled by frame. Other sheets (`work/qa/warp/*/sheet*.png`,
  `work/qa/scenes/*/sheet*.png`) are whole-screen contact sheets.
- An original-ROM run, when you need one: `.venv/Scripts/python -X utf8 tools/debug/scenes.py --orig NAME` for a
  scene (`tools/debug/scenes.tsv`). For dialogue, the Japanese line is in `script/ja/sNNN.json` and the English in
  `script/en/sNNN.json` (find it by its text).

## How to look
- Read each sheet whole first. Where text is small, zoom in with
  `python -X utf8 $SKILL/scripts/sheet.py SHEET.png --crop x,y,w,h --zoom 3 --out <scratch>.png` and read that
  (`$SKILL`: `python tools/skill.py` prints it; scratch files go in your scratchpad, not the repo).
- Zoom into every choice box, menu row and dialogue box: a few pixels of misalignment don't show at sheet scale.
  To measure one: `python -X utf8 $SKILL/scripts/inkbox.py SHOT.png x,y,w,h`.

## Judge
An `issue` is any of:
- Japanese still visible (except the standing non-bugs below);
- text overflowing a box, clipped by a frame, or running off screen; a third row in a 2-row box;
- text off-centre where the original centres it: an option in its selection box, a label, a caption, `♀` narration;
- garbage tiles, wrong or missing glyphs, a strike or stray pixels across letters;
- broken line breaks: a word split mid-line, a lone word on a row, a `<term>` split across boxes;
- an empty box where text belongs;
- a name that differs from `glossary.md`; a speaker tag that doesn't match the speaker.

Standing non-bugs, `ok`:
- text still typing out, a box mid-fade, a cursor caught mid-blink; frames with no box (scene changes, effects);
- the warp skips earlier story, so flags, party, names and backgrounds may be odd; the player's name is the default;
- English is letter pairs in fixed 12-px cells: an odd-length word leaves a half-cell gap (before `]` in speaker
  tags, before "-kun" after a name) - not a bug;
- an English line running into one more box than the Japanese, with the same speaker tag (D17: extra pages);
- a full last row putting its last cell under the advance cursor; `※` after the text in later scenes (both native);
- location captions shortened (D18); chat lines condensed (D9);
- Alan's broken English is his voice, not a mistake.

## Verdicts
Write your verdict file once you have read every sheet, one line per id in the chunk:
`id<TAB>ok|issue<TAB>what and where` (for an issue: which tile/frame, which text, what is wrong).
Then return a short summary: counts, and the issues one per line.
