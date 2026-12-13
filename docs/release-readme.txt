Tokyo Majin Gakuen Kenpuuchou (Nintendo DS) - English translation v{VERSION}
==========================================================================

Unofficial fan translation of Tokyo Majin Gakuen Kenpuuchou (Marvelous Entertainment, 2008, Japan only) into
English. This zip holds a patch only. You need your own dump of the Japanese game. Do not ask for, or share,
pre-patched ROMs.

What you need (No-Intro: "Tokyo Majin Gakuen - Kenpuuchou (Japan)", game code YYMJ):

  Tokyo Majin Gakuen - Kenpuuchou (Japan).nds
    {BASE}
    MD5 c7698fb2d95069e873a802418555cbde

How to patch
------------
1. Get an xdelta3 patcher: xdelta3 (command line), Delta Patcher / xdelta UI (Windows), or the online
   patcher at https://www.marcrobledo.com/RomPatcher.js/ .
2. Apply TMGK_NDS_EN_v{VERSION}.xdelta to the .nds. Command line:
     xdelta3 -d -s "Tokyo Majin Gakuen - Kenpuuchou (Japan).nds" TMGK_NDS_EN_v{VERSION}.xdelta "Tokyo Majin Gakuen - Kenpuuchou (English).nds"

Patched ROM:
  {PATCHED}

Start from a cold boot. Savestates made with another build or the Japanese game show garbled text (the
English letters are drawn by code loaded at boot); in-game save files (.sav) carry over.

Tested in DeSmuME (automated QA) and melonDS (playtests).

What is translated
------------------
  Story dialogue, choices, chats, combo captions    English
  Menus, battle, items, techniques, encyclopedia    English
  Name entry, profile, birthplace and birthday      English
  Chapter cards, battle banners, terrain badges,    English (redrawn graphics)
    signboards, newspaper masthead, staff rolls
  Opening and ending movie credits                  English
  Oboro Kitan side stories, quiz, music player      English (BGM track titles still Japanese)
  Voices and songs                                  Japanese audio (voice lines subtitled in the music player)
  Logos, calligraphy, dense print in pictures       left as art

Style: Japanese honorifics kept (-kun, -san, -sensei), given name first (Tatsuma Hiyuu).

Known issues
------------
- Text is drawn two letters per 12-px cell, so odd-length text pads its last cell with a 6-px space.
- Some chat messages are condensed to fit the 3-row chat window, and some staff-roll names are shortened to
  an initial and family name where the name cell is fixed.
- A few long item and technique names use short forms where the menu field is narrow.
- A "*" (※) after the text in later scenes is in the Japanese game too.

Report bugs (a .sav or savestate helps most):
  https://github.com/mtlgames/tokyo-majin-gakuen-kenpuuchou/issues

Credits
-------
Translation, tools and hacking: mtlgames, made with extensive AI assistance (Claude by Anthropic). The story
English builds on the team's PS1 translation (tokyo-majin-gakuen-kenpuuchou-psx). Fonts: X11 misc-fixed,
Liberation Sans Narrow, Anton, Patrick Hand, TeX Gyre Pagella (licences in the repository's docs/fonts.md).
Corrections are very welcome. Tokyo Majin Gakuen Kenpuuchou is (c) Marvelous Entertainment and its licensors.
This project is not affiliated with them.
