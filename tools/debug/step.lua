-- Debug: hold the story step (SAVE+6, see docs/re/debug-tool.md) at least STEP every frame; the game only
-- increments it, so the next step it starts is STEP+1.  emu.py ... --script tools/debug/step.lua --var STEP=14
local SAVE = 0x02188614
local step, from = assert(STEP, "set --var STEP=n"), FROM or 0   -- FROM: first frame to write (after New Game)
L.on_frame(function(f)
  if f >= from and memory.readword(SAVE + 6) < step then
    memory.writeword(SAVE + 6, step)
    L.log(string.format("f%d step := %d", f, step))
  end
end)
