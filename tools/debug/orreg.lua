-- Debug: when arm9 executes OR_AT, OR the register OR_REG (default r0) with OR_VAL. Needs emu.py --debugger for
-- code loaded at run time (PAK modules). Example: battle unit menu buttons (module CN1_MajinMenuScriptAPI at
-- 0x02198910, arg1 = button mask read into r0 before 0x02198970):  --var OR_AT=0x02198970 --var OR_VAL=0x1FF
-- OR_FROM: first frame (other modules load at the same address earlier).
local reg, frame = 'arm9.r' .. (OR_REG or 0), 0
L.on_frame(function(f) frame = f end)
L.on_exec(OR_AT, function()
  if frame < (OR_FROM or 0) then return end
  local v = memory.getregister(reg)
  memory.setregister(reg, bit.bor(v, OR_VAL))
  L.log(string.format('orreg %08X %s %X -> %X', OR_AT, reg, v, bit.bor(v, OR_VAL)))
end)
