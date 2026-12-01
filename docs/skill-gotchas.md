# Skill gotchas

One line each: the skill reference file it belongs in, then the fact.
- emulator-qa.md: DeSmuME Lua memory.readbyte inside a memory.registerread callback re-fires the callback (C stack overflow): guard with a busy flag.
