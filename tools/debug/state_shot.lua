-- Load a DeSmuME savestate after a short cold boot (loading it on frame 1 leaves a grey screen in the
-- headless QA fork), then play STEPS and save PNGs.  Driven by tools/debug/state_shot.py.
-- Globals set by the caller: STATE, OUT (dir with trailing slash), STEPS = { {frames, touch_x|nil, touch_y, shot} }
local BOOT = 120
local n, i, left = 0, 0, 0
emu.registerafter(function()
  n = n + 1
  if n == BOOT then savestate.load(STATE) end
  if n <= BOOT + 10 then return end
  if left == 0 then
    i = i + 1
    local s = STEPS[i]
    if not s then os.exit(0) end
    left = s[1]
    if s[2] then stylus.set({ x = s[2], y = s[3], touch = true }) else stylus.set({ touch = false }) end
  end
  if STEPS[i][5] then joypad.set({ [STEPS[i][5]] = true }) end
  left = left - 1
  if left == 0 then
    stylus.set({ touch = false })
    if STEPS[i][4] then gui.savepng(OUT .. STEPS[i][4] .. '.png') end
  end
end)
