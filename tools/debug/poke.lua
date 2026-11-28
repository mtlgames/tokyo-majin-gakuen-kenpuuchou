-- Debug: write POKE_VAL at POKE_ADDR once at frame POKE_FROM (byte; u16 with POKE_WORD=1). Examples
-- (save struct 0x02188614, docs/re/debug-tool.md): Old School floor SAVE+8 = 0x0218861C, scenario mode SAVE+4.
--   emu.py ... --script tools/debug/poke.lua --var POKE_ADDR=0x0218861C --var POKE_VAL=9 --var POKE_FROM=3000
local addr, val, from = assert(POKE_ADDR, "set POKE_ADDR"), assert(POKE_VAL, "set POKE_VAL"), POKE_FROM or 0
local done = false
L.on_frame(function(f)
  if done or f < from then return end
  local old = POKE_WORD and memory.readword(addr) or memory.readbyte(addr)
  if POKE_WORD then memory.writeword(addr, val) else memory.writebyte(addr, val) end
  done = true
  L.log(string.format("f%d [0x%08X] %d := %d", f, addr, old, val))
end)
