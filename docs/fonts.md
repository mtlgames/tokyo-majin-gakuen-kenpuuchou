# Fonts

Every font or glyph sheet the build reads ends up inside the released patch, so its licence must allow that. One row
per file; a font with no known licence doesn't go into a release.

| File | Source (URL, version) | Licence | Redistributable in a patch | Used for | Changes made |
|---|---|---|---|---|---|
| `font/latin.txt` | X11 misc-fixed 6x12, https://gitlab.freedesktop.org/xorg/font/misc-misc (converted by tools/make_latin.py) | public domain | yes | dialogue digraphs (half-cell letters), sprite-cell text, item card names | ASCII only, strokes only (font.py adds the shadow), hand edits |
| `font/LiberationSansNarrow-Regular.ttf`, `-Bold.ttf` | Liberation Fonts 1.07.5 (Copyright 2010 Oracle; name table, checked 2026-12-13) | Liberation Fonts license: GPL-2.0 (`font/LICENSE-Liberation.txt`) plus Red Hat's font exception (https://fedoraproject.org/wiki/Licensing/LiberationFontLicense: "if you create a document which uses this font, and embed this font or unaltered portions of this font into the document, this font does not by itself cause the resulting document to be covered by the GNU General Public License"). Not OFL: only Liberation 2.x is OFL. | yes, as rendered glyphs: the patch carries bitmaps drawn with it, no font program, so the GPL does not reach the patch (and the exception covers embedding) | chapter card heads and readings, feng-shui narration (tools/bgtext.py) | - |
| `font/Anton-Regular.ttf` | https://github.com/googlefonts/AntonFont | OFL 1.1 (`font/LICENSE-Anton.txt`) | yes, as rendered glyphs | chapter card titles (tools/bgtext.py) | - |
| `font/PatrickHand-Regular.ttf` | https://github.com/google/fonts/tree/main/ofl/patrickhand (1.003, copied from the PS1 repo 2026-12-08) | OFL 1.1 (`font/LICENSE-PatrickHand.txt`) | yes, as rendered glyphs | handwriting in pictures: blackboard, letter (tools/bgtext.py photos) | - |
| `font/texgyrepagella-bold.otf` | TeX Gyre Pagella, GUST | GUST Font License 1.0 (`font/LICENSE-TeXGyre.txt`) | yes, as rendered glyphs | transition-screen verses (tools/bgtext.py) | - |
| Game fonts (NFTR in main.pak) | original game | the publisher's; not in this repo | patched in place only | everything else | pair glyphs drawn at run time (tools/namehack.py) |
