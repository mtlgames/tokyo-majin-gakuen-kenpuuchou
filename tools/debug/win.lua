-- Debug: win the current battle at once. Battle object obj (0x021C822C in ch3 battles): sub-phase word [obj+8]
-- picks a handler from the table at 0x02168064: 2 = battle, 3 = victory ("Katidoki"), 4 = defeat ("Yomikuni").
-- The battle handler 0x020B84C0 reads the result word [[obj+0x58]+0x32C4] (0 = going on, 1 = won, 2 = lost) and
-- switches phase with its cleanup; writing 3 to [obj+8] directly froze the emulator after the victory screen.
-- From WIN_FROM on, the first frame the phase is 2 this sets the result to 1.
--   emu.py ... --script tools/debug/win.lua [--var WIN_FROM=frame] [--var WIN_OBJ=0x...] [--var WIN_ALL=1]
-- 0x021C822C in the original layout; the translated arm9 starts the heap namehack.BLOB_RESERVE (0xA000) later
local obj, from = WIN_OBJ or (0x021C822C + 0xA000), WIN_FROM or 0
local done = false
L.on_frame(function(f)
  if f < from then return end
  if memory.readdword(obj + 8) ~= 2 then
    if WIN_ALL then done = false end   -- WIN_ALL: win every battle (Old School floors follow one another)
    return
  end
  if done then return end
  local res = WIN_RESULT or 1   -- --var WIN_RESULT=2: lose instead (game-over scene)
  memory.writedword(memory.readdword(obj + 0x58) + 0x32C4, res)
  done = true
  L.log(string.format("f%d battle result := %d", f, res))
end)
