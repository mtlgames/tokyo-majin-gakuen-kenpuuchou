# Bugs

Rolling checklist from agent playtests (`docs/playtester-brief.md`). Sessions in `work/playtest/<name>/`; re-check a
session on a new build with `tools/debug/replay.py SESSION --sav work/states/user-2026-10-24.dsv --steps N,..`.

## 2026-10-25 battle prep + prologue battle (user save, ptA party/status, ptB battle, ptC save/load/config)

- [x] ptC 0002 - save/load slot: "Hiyuu Tatsuma啄" stray glyph (label buffer 4 cells, "Tatsuma" filled it; allocator +8 cells)
- [x] ptC 0010 - save/load card ch.1 (bright) still Japanese; kanji header tops showed above the English band
- [x] ptC 0025-0036 - config screen all Japanese (labels, On/Off, play time)
- [x] ptA 0014-0036, ptB 0018-0104 - technique names, furigana, descriptions, map banner and attack ribbon Japanese (skills.py)
- [x] ptA 0017, 0032 - equipment Info card descriptions Japanese; "かし" furigana over the name
- [x] ptA 0014, ptB 0015 - empty slots "なし"; skill info 【属性】/【種別】/マス
- [x] ptB 0010 - map panel "1HiyuuTatsuma"/"1HouraijiKyoui" (now the given name only)
- [x] ptB 0010 - map panel "Range"/"Resist" labels under the icons (tiny 3x5 labels); prep panel 射界/耐性 too
- [x] ptB 0012 - unit list tab 全て (ALL / ALLY / FOE)
- [x] ptB 0032 - "Cncl" buttons (now "Back")
- [ ] ptB 0012 - unit list: "Kyouichi" (4 cells) runs into the LV column ("Kyouichi1")
- [ ] ptB 0025 - Controls help pages: full-screen picture text, Japanese
- [ ] ptB 0007-0008 - battle transition card 剣戟之間, map banner and victory-condition banner (vertical art)
- [ ] ptA 0017, ptB 0050 - item name on Info card / drop card starts at screen x 0 (first letter's left column clipped)
- [ ] ptA 0007 - party popup name chips: "Kyouichi" fills its 49 px chip edge to edge
- [ ] ptC 0008 - save slot and status panel: surname first ("Hiyuu Tatsuma")
- [ ] ptC 0020 - slot saved in a play.py session showed empty in Load (likely harness: backup memory not carried in states)
- [ ] ptB - victory, level-up and results screens not reached yet
