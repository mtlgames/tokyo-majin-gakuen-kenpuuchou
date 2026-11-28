-- Debug: who fills the native task args? Logs writes to the arg-array pointer 0x02187EE8 (host get_arg(i) =
-- (*0x02187EE8)[i], vtable 0x021708B0+4) and then to arg slots 0..3 of each new array, with pc and lr.
-- Between AW_FROM and AW_TO.   emu.py ... --script tools/debug/argwatch.lua --var AW_FROM=10300 --var AW_TO=10400
local frame, watched = 0, {}
L.on_frame(function(f) frame = f end)
local function on() return frame >= (AW_FROM or 0) and frame <= (AW_TO or 1e9) end
local function reg(n) return memory.getregister('arm9.r' .. n) end
L.on_write(0x02187EE8, 0x02187EEB, function()
  if not on() then return end
  local p = memory.readdword(0x02187EE8)
  L.log(string.format('f%d argptr := %08X pc %08X lr %08X', frame, p, reg(15), reg(14)))
  if p >= 0x02000000 and p < 0x02400000 and not watched[p] then
    watched[p] = true
    L.on_write(p, p + 15, function(a)
      if not on() then return end
      L.log(string.format('f%d arg write %08X pc %08X lr %08X r0 %08X r1 %08X', frame, a or 0, reg(15), reg(14), reg(0), reg(1)))
    end)
  end
end)
