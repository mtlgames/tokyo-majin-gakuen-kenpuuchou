# Skill gotchas

One line each: the skill reference file it belongs in, then the fact.

- emulator-qa.md: a tour pool using ThreadPoolExecutor.map logs in submit order, so one hung emulator (DeSmuME froze mid-run) hid every later result for hours; log with as_completed and keep emu.py --timeout near frames/40, not frames/20. Agents may be refused taskkill, so a hung run can't be stopped by the next worker.
- emulator-qa.md: DeSmuME Lua memory.readbyte inside a memory.registerread callback re-fires the callback (C stack overflow): guard with a busy flag.
- graphics.md: before calling text "built at run time", render the BG layer from a ppudump (BGxCNT char/screen base) and decode raw tile/palette/map triplets (.bin x3) in the screen's dir; vramfind missed a raw 4bpp panel here.
- platform-nds.md: an NCER can have two same-size NCGR copies (ncer-1 with RAHC byte 0x24 = 1 and ncer+1 with 0); some screens load the ncer-1 copy, so redraw both.
- emulator-qa.md: review_agent.py via vqa.py at -j 3 failed ~30 chunks silently (empty stderr) once; rerunning the todo list finished them.
- references/platform-nds.md: menu modules can hold their own plain-SJIS text tables in .bin leaves next to their NCGR/NCER (Oboro music player PAK 0/18 050-196); a leaf-level SJIS scan of every module beats concluding 'graphics' from a VRAM look. One record header had 'A' where NUL was expected (VO_009_48): parse terminators leniently.
