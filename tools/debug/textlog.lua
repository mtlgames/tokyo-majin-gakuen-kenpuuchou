-- Text coverage: log "TEXT <hex offset>" the first time the game reads a line start of the loaded scenario text
-- (script slot pointer 0x0218F5D8 -> text buffer, found by RAM search 2026-12-01, s004 warp). Offsets are into the
-- text leaf the run plays. NOT USABLE YET: the buffer holds the leaf's first ~160 bytes only (s004 warp, f1800:
-- byte 159 on differs from the leaf), so the script is streamed or parsed elsewhere; find that reader next.
--   emu.py ... --script tools/debug/textlog.lua [--var TEXT_LEN=0x20000]
local PTR, LEN = 0x0218F5D8, TEXT_LEN or 0x20000
local base, seen, busy = 0, {}, false
local function on_read(addr)
  local off = addr - base
  if busy or seen[off] then return end
  busy = true   -- memory.readbyte fires this hook again
  if off == 0 or memory.readbyte(addr - 1) == 0x0A then
    seen[off] = true
    L.log(string.format("TEXT %X", off))
  end
  busy = false
end
L.on_frame(function(f)
  local b = memory.readdword(PTR)
  if b == base or b < 0x02000000 or b >= 0x02400000 then return end
  if base ~= 0 then memory.registerread(base, LEN, nil) end
  base, seen = b, {}
  L.log(string.format("f%d TEXTBASE %08X", f, b))
  L.on_read(b, b + LEN - 1, on_read)
end)
