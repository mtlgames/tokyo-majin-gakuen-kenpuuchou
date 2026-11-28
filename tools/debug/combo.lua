-- Debug: make combo COMBO_BIT available to the acting unit. 0x02083B54 (unit command menu) calls 0x0208953C,
-- which fills a 38-bit set of usable combos at [r10+0xD0]; any set bit enables the Combo button (0x020C1D0C).
-- We OR our bit in right after that call (0x02083C1C). Needs emu.py --debugger (JIT skips exec hooks).
--   emu.py ... --debugger --script tools/debug/combo.lua --var COMBO_BIT=10
L.on_exec(0x02083C1C, function()
  local base = memory.getregister('arm9.r10') + 0xD0 + 4 * math.floor(COMBO_BIT / 32)
  local v = memory.readdword(base)
  memory.writedword(base, bit.bor(v, bit.lshift(1, COMBO_BIT % 32)))
  L.log(string.format('combo.lua [%08X] %08X -> bit %d', base, v, COMBO_BIT))
end)
