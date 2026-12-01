-- Debug: who reads RW_LO..RW_HI? Like the skill's watch.lua, plus lr and the code addresses on the stack (callers
-- of a hook in the blob). One line per distinct pc+lr, from frame RW_FROM.
--   scenes.py NAME --script tools/debug/readwatch.lua --var RW_LO=0x0218BA03 --var RW_HI=0x0218BA0F --var RW_FROM=2000
-- --var RW_WRITE=1 watches writes instead.
local frame, seen = 0, {}
L.on_frame(function(f) frame = f end)
local function reg(n) return memory.getregister('arm9.r' .. n) end
local kind = RW_WRITE and 'write' or 'read'
L['on_' .. kind](RW_LO, RW_HI or RW_LO, function(a)
  if frame < (RW_FROM or 0) then return end
  local key = string.format('%08X%08X', reg(15), reg(14))
  if seen[key] then return end
  seen[key] = true
  local sp, st = reg(13), {}
  for i = 0, 31 do
    local w = memory.readdword(sp + 4 * i)
    if w >= 0x02000000 and w < 0x02190000 and w % 2 == 0 then st[#st + 1] = string.format('%08X', w) end
  end
  L.log(string.format('f%d %s %08X pc %08X lr %08X r0 %08X r1 %08X r2 %08X stack %s', frame, kind, a or 0, reg(15),
    reg(14), reg(0), reg(1), reg(2), table.concat(st, ' ')))
end)
