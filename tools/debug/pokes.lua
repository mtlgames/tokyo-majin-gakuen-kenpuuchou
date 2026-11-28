-- POKES = "addr=val,addr=val" (bytes), written every frame from POKE_FROM on
local list = {}
for a, v in string.gmatch(POKES or "", "(0x%x+)=(%d+)") do list[#list + 1] = { tonumber(a), tonumber(v) } end
L.on_frame(function(f)
  if f < (POKE_FROM or 0) then return end
  for _, p in ipairs(list) do memory.writebyte(p[1], p[2]) end
end)
