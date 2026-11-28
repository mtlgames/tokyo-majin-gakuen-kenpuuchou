-- Debug: every VT_EVERY frames (default 300) scan main RAM for the word VT (a class vtable) and log where it sits.
-- Tells whether a screen object exists at that moment. Translated arm9: vtables don't move (data before the blob).
--   emu.py ... --script tools/debug/vtscan.lua --var VT=0x02176E80 [--var VT_EVERY=300]
local vt, every = VT, VT_EVERY or 300
L.on_frame(function(f)
  if f % every ~= 0 then return end
  local hits = {}
  for a = 0x02180000, 0x023FFFFC, 4 do
    if memory.readdword(a) == vt then hits[#hits + 1] = string.format('%08X', a) end
  end
  if #hits > 0 then L.log(string.format('f%d vt %08X at %s', f, vt, table.concat(hits, ' '))) end
end)
