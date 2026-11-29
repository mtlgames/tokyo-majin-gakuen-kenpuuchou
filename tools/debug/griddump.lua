-- Debug: dump the battle grid once at frame GRID_AT. BATTLE = battle object (r10 of the unit menu 0x02083B54);
-- world = [BATTLE+4]; cell (x, y) holds a unit slot at world+0xB5A+y*35+x (1..11 ally, 12..31 enemy, 0 empty);
-- the acting unit's cell is world+0x32D0/+0x32D2 (s16). Rows with no unit are skipped.
L.on_frame(function(f)
  if f ~= GRID_AT then return end
  local w = memory.readdword(BATTLE + 4)
  local ax, ay = memory.readwordsigned(w + 0x32D0), memory.readwordsigned(w + 0x32D2)
  L.log(string.format('grid f%d world=%08X actor=(%d,%d)', f, w, ax, ay))
  for y = 0, 34 do
    local row, any = {}, false
    for x = 0, 34 do
      local s = memory.readbyte(w + 0xB5A + y * 35 + x)
      if s ~= 0 and s ~= 0xFF then any = true end
      row[#row + 1] = (s == 0) and '..' or string.format('%02X', s)
    end
    if any then L.log(string.format('y%02d %s', y, table.concat(row, ' '))) end
  end
end)
