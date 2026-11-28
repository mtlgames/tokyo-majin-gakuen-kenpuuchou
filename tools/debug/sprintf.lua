-- Debug: log sprintf (0x02003954: r0 dest, r1 format, r2.. args) between SP_FROM and SP_TO, with lr: which code
-- loads which named resource (formats like "%s.NCGR", "%s_VRM").   emu.py ... --script tools/debug/sprintf.lua
local frame = 0
L.on_frame(function(f) frame = f end)
local function str(a)
  if a < 0x02000000 or a >= 0x02400000 then return string.format('%08X', a) end
  local t = {}
  for i = 0, 47 do
    local c = memory.readbyte(a + i)
    if c == 0 then break end
    t[#t + 1] = (c >= 32 and c < 127) and string.char(c) or string.format('\\x%02X', c)
  end
  return table.concat(t)
end
L.on_exec(0x02003954, function()
  if frame < (SP_FROM or 0) or frame > (SP_TO or 1e9) then return end
  local r = function(n) return memory.getregister('arm9.r' .. n) end
  L.log(string.format('f%d sprintf "%s" "%s" lr %08X', frame, str(r(1)), str(r(2)), r(14)))
end)
