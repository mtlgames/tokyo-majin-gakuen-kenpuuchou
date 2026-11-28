-- Debug: log each address in RW_LO..RW_HI read between frames RW_FROM and RW_TO (first read only, with pc).
--   emu.py ... --script tools/debug/readwatch.lua --var RW_LO=0x02188614 --var RW_HI=0x0218991A --var RW_FROM=10300 --var RW_TO=10400
local frame, seen = 0, {}
L.on_frame(function(f) frame = f end)
L.on_read(RW_LO, RW_HI, function(addr)
  if frame < RW_FROM or frame > RW_TO then return end
  local pc = memory.getregister('arm9.r15')
  local k = addr * 1 .. ':' .. pc
  if seen[k] then return end
  seen[k] = true
  L.log(string.format('f%d read %08X pc %08X', frame, addr, pc))
end)
