-- Debug: hold the story step (SAVE+6, see docs/re/debug-tool.md) at least STEP every frame; the game only
-- increments it, so the next step it starts is STEP+1.  emu.py ... --script tools/debug/step.lua --var STEP=14
local SAVE = 0x02188614
local step, from = assert(STEP, "set --var STEP=n"), FROM or 0   -- FROM: first frame to write (after New Game)
local passed = false   -- once the game moves past STEP, let go: after the credits it resets the step (wrap)
local off = (MODE or 0) >= 3 and 8 or 6   -- MODE 3-5: the other scenario set, step at SAVE+8
local last
L.on_frame(function(f)
  if f < from then return end
  if passed then   -- log the game's own step changes (e.g. the wrap after the credits)
    local cur = memory.readword(SAVE + off)
    if cur ~= last then L.log(string.format("f%d step %d (mode %d)", f, cur, memory.readbyte(SAVE + 4))); last = cur end
    return
  end
  if MODE and memory.readbyte(SAVE + 4) ~= MODE then memory.writebyte(SAVE + 4, MODE) end
  local cur = memory.readword(SAVE + off)
  if cur > step then passed = true; L.log(string.format("f%d step %d, released", f, cur)) return end
  if cur < step then
    memory.writeword(SAVE + off, step)
    L.log(string.format("f%d step := %d", f, step))
  end
end)
