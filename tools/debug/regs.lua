-- Debug: log registers r0-r3 (and lr) whenever arm9 executes one of REGS_AT (comma list of hex addresses).
--   emu.py ... --script tools/debug/regs.lua --var 'REGS_AT="0x02198950,0x0219896C"'
local frame = 0
L.on_frame(function(f) frame = f end)
for s in string.gmatch(REGS_AT or "", "0x%x+") do
  local at = tonumber(s)
  L.on_exec(at, function()
    local r = function(n) return memory.getregister('arm9.r' .. n) end
    L.log(string.format('f%d at %08X r0 %08X r1 %08X r2 %08X r3 %08X lr %08X', frame, at, r(0), r(1), r(2), r(3), r(14)))
  end)
end
