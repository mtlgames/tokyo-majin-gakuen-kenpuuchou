# Free-time chat engine (メール/話: schedule screen, Tk)

Found 2026-12-13 (D37) from a cold boot of the user save (work/states/user-2026-10-24.dsv, route
work/chat/route_talk.txt = work/qa/route_sched.txt + the Kyouichi talk taps, win.lua WIN_FROM=6400; chat opens
~f38100, choice box ~f38220). Read/write watches on the row slots (work/chat/rw.lua), then arm9 disassembly.

## Layout (verified: RAM dump + watches)
- Chat object at 0x021D5900 = schedule-screen object + 0x13AC (embedded, size 0x4B8: cannot grow).
  +0x10 state, +0x11/+0x12 file numbers (TalkStr_S%02dC%02d.bin), +0x1C text window (typewriter),
  +0xC0 15 row slots x 64 bytes (12 message rows, 3 choices), +0x480 chosen choice, +0x481 row counter,
  +0x484.. choice touch rects (x 86, y 72/88/104, w 84, h 16), +0x4B4 adv_waku frame object.
- Parser 0x02100D0C: getc loop, CR dropped, LF ends a row, 15 rows, no length check (a 64-byte slot holds 63).
  Then choices are centred: pad = (14 - strlen) / 2 half-width `~` (0x02174D24, drawn as U+FF5C, 6 px) into a
  64-byte stack buffer.
- States 0x021005CC: 2 = row 0, 3 = wait for the line, rows 1-2, then choices; 4/5 = reply rows (choice+1)*3+i;
  6 = wait for A/touch. Row display 0x021010A0(obj, row): SJIS -> UTF-16 (0x209D200), 0x020D11D4 appends one
  line to the text window.
- Text window 0x020D0F98..: canvas 256 x 64 (created at 0x02100D78), line = 16 px; a line at y >= 64 clears it
  first, so it holds 4 lines. Canvas position fx32 at 0x02100D88..: x 8, y 178 (0xB2000; 3 lines visible above the
  screen edge, the 4th was off screen).

## The "wider choices freeze" (D9) — root cause (verified by code; the 2026-11-29 marker test changed rows and
choices together)
A choice over 14 bytes made (14 - len) negative; `lsrs` turned it into ~2^31 and the pad loop wrote `~` over the
stack until the game hung. Rows were never the limit: a row is just 256 px wide (21 cells incl. 【name】).

## Choice box (verified: label dump work/chat/label.lua, cell maps)
- Built by the menu script (0,3,13) = ARM code ("CN1_MajinMenuScriptAPI", API calls through a vtable): frame
  "plan_talk_n" NCER (0,3,1) cell 0 (104 x 64, 6 OBJs) and three bars NCER (0,3,5) cells 0-2 (88 px, 3 x 32x16) at
  x 84 (`mov r2, #0x54000` at script +0xD0/0x154/0x1CC/0x244), labels (font plan_talk_font_n) 96 x 16 at x 86
  (+0x368; width = 0x10 + 0x50 at +0x338). A label clips at its 96 px; the frame's interior OBJs (x 56, 32x32) and
  the bars' middle OBJ (x 32) are plain texture, so repeating them widens without new tiles.

## D37 patch (tools/chattext.py patch_arm9, routines in the hook blob)
- Choice pad: `rsbs/asrs/ble` = no pad when negative, so long choices no longer freeze; centre width 24 bytes.
- Choice box 64 px wider (chattext.widen_choices): frame/bars x 52, interior OBJs repeated, labels 160 px at x 56,
  touch rects x 54 w 148 (arm9 0x021004E8/F8). Choices up to 12 cells (CHOICE_CELLS).
- 4 rows per message: the parser reads 19 rows; rows 15-18 (row 4 of each message, after the choices in the
  file) go to `p_chatx` in the blob (chat_row6/chat_row1). The display takes row msg*4+i (chat_rowd: i = 3 ->
  p_chatx, else slot msg*3+i); loop bounds 3 -> 4, reply index (choice+1)*4. Canvas y 178 -> 162 so all 4 lines
  show. Every leaf must be in the 19-row layout (chattext.patch asserts all 302).
