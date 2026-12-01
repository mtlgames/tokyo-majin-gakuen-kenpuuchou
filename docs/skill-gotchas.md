# Skill gotchas

One line each: the skill reference file it belongs in, then the fact.

- emulator-qa.md: a tour pool using ThreadPoolExecutor.map logs in submit order, so one hung emulator (DeSmuME froze mid-run) hid every later result for hours; log with as_completed and keep emu.py --timeout near frames/40, not frames/20. Agents may be refused taskkill, so a hung run can't be stopped by the next worker.
- emulator-qa.md: DeSmuME Lua memory.readbyte inside a memory.registerread callback re-fires the callback (C stack overflow): guard with a busy flag.
- graphics.md: before calling text "built at run time", render the BG layer from a ppudump (BGxCNT char/screen base) and decode raw tile/palette/map triplets (.bin x3) in the screen's dir; vramfind missed a raw 4bpp panel here.
- platform-nds.md: an NCER can have two same-size NCGR copies (ncer-1 with RAHC byte 0x24 = 1 and ncer+1 with 0); some screens load the ncer-1 copy, so redraw both.
- emulator-qa.md: review_agent.py via vqa.py at -j 3 failed ~30 chunks silently (empty stderr) once; rerunning the todo list finished them.
- references/platform-nds.md: menu modules can hold their own plain-SJIS text tables in .bin leaves next to their NCGR/NCER (Oboro music player PAK 0/18 050-196); a leaf-level SJIS scan of every module beats concluding 'graphics' from a VRAM look. One record header had 'A' where NUL was expected (VO_009_48): parse terminators leniently.
- emulator-qa.md: emu.py `--var NAME=LUA` pastes the value as Lua into the head line, outside L.safe: an unquoted string (POKES=0x..=237,..) is a syntax error that never reaches ERRFILE, so the run idles to --timeout with 0 shots instead of exit 2. Quote strings (`--var 'X=".."'`); emu.py could compile the head and fail fast.
- emulator-qa.md (Windows): a tour at -j 4 beside 6 hung DeSmuME processes lost 91/96 warps to rc 0xC0000142 (STATUS_DLL_INIT_FAILED, python/emulator could not start); retrying after a wait works (tools/tour.py).
- emulator-qa.md (Visual QA): reviewer agents reading whole contact sheets passed 10/10 stress sheets while a 12-letter name ran over the status panel's Lv label: names/overflow need zoomed crops (sheet.py --crop --zoom) in the stress manifest, not sheet-scale review.
references/emulator-qa.md: DeSmuME headless runs can hang for hours at an early frame (no new shots) under parallel load; a tour driver needs a no-new-shot watchdog that kills the process tree (emu.py --timeout alone waited 2.7 h).
- translation.md (wrap/extra pages): a greedy wrap plus extra pages left one word alone on row 2 or on its own page in ~40% of tour sheets (vqa flags each); wrap at the narrowest width that keeps the row count (binary search, greedy rows are monotonic in width). Do it before the first tour: a wrap change re-tours everything.
- emulator-qa.md: on Windows, many concurrent DeSmuME+python processes (-j 5 tours) fail to start with rc 0xC0000142 (STATUS_DLL_INIT_FAILED, desktop heap); a child that fails this way prints nothing, so a wrapper's 'failed' with empty output is this too. Keep -j <= 2 and retry on that rc.
