# Movies (`majin_kenpuu.mods`, `majin_oboro.mods`)

Mobiclip `.mods`, 256x192, 15 fps, sound SX ("vx_audio") 48 kHz stereo. Verified 2026-12-29 (tools/movies.py, melonDS DS 1.4.0
and DeSmuME libretro cores).

- **File:** header (u32 at 0x08 chunks, 0x20 largest chunk + 4, 0x24 sound codebooks, 0x28 key frame table, 0x2C its
  length), chunks, codebooks, key frame table (frame, offset). Chunk: u32 `size << 14 | sound blocks` (always 25), picture,
  sound, zeros to a multiple of 4.
- **What the player needs (verified, one broken film each):** the sound starts right where the picture's bits end (4 bytes of
  padding in between: noise), and a key frame has 4 more bytes before its sound (left out: noise). Their value does not
  matter (new key frames get zeros). Key frames may sit elsewhere than in the original.
- **Sound packets are a chain:** each builds on the one before; one lost packet spoils everything up to the next original key
  frame.
- **mobipeg's reader (up to v5.0) cuts some original chunks wrong.** Its encoder ends chunks with `[pad 0-3][?][u16 sound size]`,
  and its reader takes any chunk that ends that way for marked: 10 of 3,998 in Oboro (247, 938, 1335, 1351, 1359, 1397, 1408,
  3881, 3884, 3908), none in Kenpuu. In v1.0/v1.1 that made Oboro silent from 16.5 to 60.8 s, lost 62.5-107.7 s, left
  213.7-266.5 s without sound and put blocks into pictures 938-1267 and 1397-1406. Read films only through
  `movies.padded` (4 zero bytes after each chunk). A comparison that reads both films with mobipeg as they are misses the
  first silence: the original loses the same sound.
- **Reach them in game:** `scenes.py --step 219` (or 236) plays Kenpuu. One film screen plays both (0x0205BAEC): byte
  0x0218B9F4 1 = `majin_kenpuu.mods` (name at 0x02170C50), 2 = `majin_oboro.mods` (0x02170C64). The game writes the byte in the
  frame it reads it, so to see Oboro write its name over 0x02170C50 in RAM once New Game runs. Oboro ends 266.5 s after its start.
