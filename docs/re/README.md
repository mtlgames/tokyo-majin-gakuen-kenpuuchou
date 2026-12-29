# Reverse-engineering notes

One file per subsystem (text engine, pointers, compression, font, graphics). Mark every finding with how far it is
proven, so a later session doesn't build on a guess:

- **verified** - and how: a decoded known string, a corrupt-and-boot test, a breakpoint hit on the drawing path, a
  passing roundtrip test. Name the test or savestate.
- **guess** - and why it seems likely (byte pattern, another game, an earlier patch's notes). Promote it to verified
  before code depends on it.

Addresses are for the dump in `rom.sha1` unless a note says otherwise.

| File | Covers | State |
|---|---|---|
| `graphics.md` | graphics-text survey: NCER cells, title cards, transition screens, what is still Japanese | verified (in-game shots) |
| `debug-tool.md` | story step (SAVE+6), step table, scene warps (tools/debug/scenes.py) | verified (shots); types 2/3/4 open |
| `oboro-psx.md` | Oboro Kitan scripts s142-s208 vs the PS1 disc's English (sister repo): map, cuts, wording changes | verified (text compare) |
| `chat.md` | free-time chat engine: row slots, parser, states, choice box; D37 4-row + wide-choice patch | verified (watches, cold-boot shots) |
| `movies.md` | the two `.mods` movies: format, where the player looks for the sound, mobipeg's reading bug, how to reach them | verified (captured sound, broken films) |
| `name-entry.md` | player profile entry: name, reading, nickname, birthplace, birthday, blood type (ARM9) | verified; remaining checks listed |
| `../superpowers/specs/2026-10-07-*` | PAK, LZ11, scenario script and font formats (vertical-slice spec) | verified by tests/test_pak.py, test_lz11.py, test_scenario.py |
