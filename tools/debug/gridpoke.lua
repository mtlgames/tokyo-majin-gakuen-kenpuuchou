-- Debug: write unit slots into battle grid cells every frame from GRIDPOKE_FROM (fake a combo formation: the check
-- 0x0208953C reads only the grid). GRIDPOKES = "x,y=slot;..."; BATTLE as in griddump.lua. Logs [BATTLE+0xD0]
-- (usable-combo bits) when it changes.
local list, last = {}, nil
for x, y, s in string.gmatch(GRIDPOKES or '', '(%d+),(%d+)=(%x+)') do
  list[#list + 1] = { tonumber(x), tonumber(y), tonumber(s, 16) }
end
L.on_frame(function(f)
  if f < (GRIDPOKE_FROM or 0) then return end
  local w = memory.readdword(BATTLE + 4)
  for _, p in ipairs(list) do memory.writebyte(w + 0xB5A + p[2] * 35 + p[1], p[3]) end
  local bits = string.format('%08X %08X', memory.readdword(BATTLE + 0xD4), memory.readdword(BATTLE + 0xD0))
  if bits ~= last then L.log(string.format('gridpoke f%d combos %s', f, bits)); last = bits end
end)
