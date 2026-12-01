-- Debug: log registers r0-r3 (and lr) whenever arm9 executes one of REGS_AT (comma list of hex addresses).
--   emu.py ... --script tools/debug/regs.lua --var 'REGS_AT="0x02198950,0x0219896C"' [--var REGS_HI=1]
local frame = 0
L.on_frame(function(f) frame = f end)
for s in string.gmatch(REGS_AT or "", "0x%x+") do
  local at = tonumber(s)
  L.on_exec(at, function()
    local r = function(n) return memory.getregister('arm9.r' .. n) end
    local s = string.format('f%d at %08X r0 %08X r1 %08X r2 %08X r3 %08X lr %08X', frame, at, r(0), r(1), r(2), r(3), r(14))
    if REGS_HI then   -- also r4-r12 and [r10] (a method's this and its vtable)
      for n = 4, 12 do s = s .. string.format(' r%d %08X', n, r(n)) end
      local t = r(10)
      if t >= 0x02000000 and t < 0x02400000 then s = s .. string.format(' [r10]%08X', memory.readdword(t)) end
    end
    if REGS_DEREF then   -- also 4 words at the address in register REGS_DEREF (e.g. 3: a va_list)
      local p = r(REGS_DEREF)
      if p >= 0x02000000 and p < 0x02800000 then   -- main RAM or DTCM (stack, 0x027E0000)
        if REGS_DEREF2 then p = memory.readdword(p) end   -- va_list = pointer to the arg pointer
        for i = 0, 3 do s = s .. string.format(' [%d]%08X', i, memory.readdword(p + 4 * i)) end
      end
    end
    L.log(s)
  end)
end
