-- Debug: log every screen request (0x020592E0, screen manager method: r1 = screen key hash, looked up in the
-- registry 0x0218807C+0x2C4 that 0x02009Axx fills from (hash, factory) pairs) with the caller (lr).
--   emu.py ... --script tools/debug/screenlog.lua   (QA fork: exec hooks without --debugger)
local frame = 0
L.on_frame(function(f) frame = f end)
L.on_exec(0x020592E0, function()
  L.log(string.format('f%d screen key %08X from %08X', frame,
    memory.getregister('arm9.r1'), memory.getregister('arm9.r14')))
end)
