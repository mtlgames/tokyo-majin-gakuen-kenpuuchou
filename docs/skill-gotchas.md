# Skill gotchas

One line per gotcha: the skill reference it belongs in, then the fact.

- references/platform-nds.md: fonts sit in RAM; growing an NFTR crashed the game. Draw extra glyphs into scratch slots at run time (tools/namehack.py find hook).
- references/platform-nds.md: saves store typed names as font pair codes; pin those codes (font/name_pairs.json) or old saves show blank/garbled names after new text adds pairs.
- references/emulator-qa.md: a DeSmuME savestate caches main.pak offsets; any main.pak change makes it stale. First input after loading must be a touch (tools/debug/state_shot.py).
- references/platform-nds.md: "unused" ITCM past the autoload block is the OS ITCM arena (OS_GetInitArenaLo); a Mobiclip movie filled it and overwrote hook code there, crashing after the ending only. Put hook code in its own autoload block at the main arena start and raise the arena-lo literal (crt0 do_autoload cleans/invalidates caches per block). A warp-only untranslated debug ROM on the same route tells game bugs from ours.
- references/emulator-qa.md §emu.py: 4 DeSmuME QA-fork runs in parallel are not fully deterministic: one never drew a frame, one took a different menu branch on the same route; both fine alone. Re-run odd results alone.
- references/emulator-qa.md §emu.py: sheet.py given a directory only takes f<frame>.png; for named shots pass the files.
- references/emulator-qa.md §emu.py: a scenes-style runner with a fixed --timeout killed long routes once three runs shared the CPU; derive the timeout from the route's frame total.
- SKILL.md ground rules: the Edit tool drops a trailing tab at the end of old_string/new_string, so editing a TSV row boundary ("name\t15\t") merged two columns; end the edit string on a non-tab character.
