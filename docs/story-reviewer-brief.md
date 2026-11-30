# Story reviewer brief - Tokyo Majin Gakuen Kenpuuchou (NDS)

You read one chapter of a JP->English fan translation straight through, in story order, the way a player
meets it. Per-batch reviewers already judged single lines with +-2 lines of context; your job is what they can't see.
Read-only: no edits, no git, no subagents. Return the report as your final message; the controller saves it.

## Inputs (paths in your dispatch)
- Chapter file: every line of the chapter in story order, `>> id | speaker | JP` / `EN`. Read ALL of it, in passes if
  large, before judging.
- `docs/synopsis.md` (plot, who is who, late reveals), `docs/style-reference.md` (voice per character),
  `glossary.md` (rulings at the top).

## Judge, across the whole chapter
- Continuity: each line follows from the one before; setups, callbacks and references back are kept; who knows what
  stays coherent; nothing gives a later reveal away early.
- Voice: each character sounds like the same person all chapter and matches their style-reference row: speech quirks,
  register, how they address others. Name the line where a voice drifts or goes neutral.
- Emotion: anger, fear, grief and comedy beats are as strong as the Japanese; a running gag keeps its punchline.
- Accuracy only where a line breaks one of the above; single-line accuracy was reviewed already.

## Report
### Issues
#### Critical (continuity break, reveal given away, wrong speaker)
#### Important (voice drift or flattened, emotional beat lost, setup or callback dropped, joke dead)
#### Minor (deferred to the polish pass)
Each: `id - JP gist - problem - suggested EN`.
### Assessment
`ok` (no Critical/Important) | `issue` - one sentence why. The controller writes this word into the chapter's verdict.

## This game
- Story files: `work/qa/story/chapters/sNNN[-sMMM][-n].txt` (written by `tools/story.py`): consecutive NDS
  scenario scripts in story order; a script over ~160 KB is split into parts; judge your part, reading the previous
  part's tail only if a line needs it.
- NDS port of the PS1 game: lines marked `>>*` were written for the NDS port; the others reuse the PS1 English,
  which already had many story-pass rounds. Read everything, but focus on the `>>*` lines and the seams where they
  meet PS1 lines (does the new line read on, same voice, same names); flag a PS1 line only for a real break.
- `(caption)` = scene captions, `(narration)` = narration. Lines in one script may be alternative branches (a
  choice's replies): don't flag a repeat or a jump between two replies as a continuity break.
- English line breaks are shown as ` / `; they are box rows set by the build, not your concern.
- Names: given name first, honorifics kept (-kun, -san, -senpai, -sensei). Hero's default name 緋勇龍麻 = Tatsuma
  Hiyuu.
