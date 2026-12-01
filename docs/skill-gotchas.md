# Skill gotchas

One line each: the skill reference file it belongs in, then the fact.
- emulator-qa.md: DeSmuME Lua memory.readbyte inside a memory.registerread callback re-fires the callback (C stack overflow): guard with a busy flag.
- graphics.md: before calling text "built at run time", render the BG layer from a ppudump (BGxCNT char/screen base) and decode raw tile/palette/map triplets (.bin x3) in the screen's dir; vramfind missed a raw 4bpp panel here.
- platform-nds.md: an NCER can have two same-size NCGR copies (ncer-1 with RAHC byte 0x24 = 1 and ncer+1 with 0); some screens load the ncer-1 copy, so redraw both.
- emulator-qa.md: review_agent.py via vqa.py at -j 3 failed ~30 chunks silently (empty stderr) once; rerunning the todo list finished them.
