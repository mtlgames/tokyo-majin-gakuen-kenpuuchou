-- Debug: log the first read of each literal-pool word that points at an arm9 string (which screen uses it?).
-- WATCH = "pool=string,pool=string" (hex), from tools/debug/strwatch.py.   emu.py ... --script tools/debug/strwatch.lua
local frame, seen = 0, {}
L.on_frame(function(f) frame = f end)
for pool, s in string.gmatch(WATCH or "", "(0x%x+)=(0x%x+)") do
  local p, str = tonumber(pool), s
  L.on_read(p, p + 3, function()
    if seen[p] then return end
    seen[p] = true
    L.log(string.format('f%d strwatch %s read at pool %08X (pc %08X)', frame, str, p, memory.getregister('arm9.r15')))
  end)
end
