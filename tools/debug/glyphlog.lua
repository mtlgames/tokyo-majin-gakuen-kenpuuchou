-- Text coverage probe: every glyph code the game looks up (NNS_G2dFontFindGlyphIndex 0x0201060C, r1 = code;
-- our find hook branches from there), logged per frame as "G <frame> <hex code> <hex code> ..." with consecutive
-- repeats of the same frame's sequence dropped. tools/textcover_tl.py matches messages' code runs against it.
--   emu.py ... --script tools/debug/glyphlog.lua
local FIND = 0x0201060C
local codes, last = {}, ""
L.on_exec(FIND, function()
  codes[#codes + 1] = string.format("%X", memory.getregister("arm9.r1"))
end)
L.on_frame(function(f)
  if #codes == 0 then return end
  local s = table.concat(codes, " ")
  codes = {}
  if s ~= last then
    L.log("G " .. f .. " " .. s)
    last = s
  end
end)
