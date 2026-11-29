-- Debug: log the combo table the check 0x0208953C walks: [[battle+4]+0x3188+0x20], count at +0x24, 0x24-byte
-- records (+0x18 partner count, +0x1C/+0x20 member masks). Hooked at the check's start (r0 = battle object);
-- also logs the partner count/mask at the table walk 0x020898F4 (only reached next to an enemy). Needs --debugger.
local dumped, walks = false, 0
L.on_exec(0x0208953C, function()
  if dumped then return end
  dumped = true
  local w = memory.readdword(memory.getregister('arm9.r0') + 4) + 0x3188
  local tab, n = memory.readdword(w + 0x20), memory.readword(w + 0x24)
  L.log(string.format('hojin f%d battle=%08X table=%08X count=%d', L.frame, memory.getregister('arm9.r0'), tab, n))
  for i = 0, math.min(n, 64) - 1 do
    local s = {}
    for k = 0, 0x20, 4 do s[#s + 1] = string.format('%08X', memory.readdword(tab + i * 0x24 + k)) end
    L.log(string.format('  rec %2d %s', i, table.concat(s, ' ')))
  end
end)
L.on_exec(0x020898F4, function()
  if walks >= 8 then return end
  walks = walks + 1
  L.log(string.format('walk f%d partners=%d mask=%08X', L.frame,
    memory.getregister('arm9.r4'), memory.getregister('arm9.r5')))
end)
