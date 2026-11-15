# Skill gotchas

One line per gotcha: the skill reference it belongs in, then the fact.

- references/platform-nds.md: fonts sit in RAM; growing an NFTR crashed the game. Draw extra glyphs into scratch slots at run time (tools/namehack.py find hook).
- references/platform-nds.md: saves store typed names as font pair codes; pin those codes (font/name_pairs.json) or old saves show blank/garbled names after new text adds pairs.
- references/emulator-qa.md: a DeSmuME savestate caches main.pak offsets; any main.pak change makes it stale. First input after loading must be a touch (tools/debug/state_shot.py).
