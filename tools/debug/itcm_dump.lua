-- Debug: dump ITCM (0x01FF8000-0x01FFFFFF, where tools/namehack.py puts the hook code) to <out>/itcm_<frame>.bin
-- every ITCM_EVERY frames (default 600).   emu.py ... --script tools/debug/itcm_dump.lua [--var ITCM_EVERY=300]
local every = ITCM_EVERY or 600
L.on_frame(function(f)
  if f % every ~= 0 then return end
  local t = {}
  for a = 0x01FF8000, 0x01FFFFFF, 4 do
    local w = memory.readdword(a)
    t[#t + 1] = string.char(w % 256, math.floor(w / 256) % 256, math.floor(w / 65536) % 256, math.floor(w / 16777216) % 256)
  end
  local fh = assert(io.open(OUT .. string.format("itcm_%06d.bin", f), "wb"))
  fh:write(table.concat(t))
  fh:close()
end)
