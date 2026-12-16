# Glossary - Tokyo Majin Gakuen Kenpuuchou

Binding for every translator and reviewer. Agents propose additions in reports; only the controller edits this file.
tools/validate.py and tools/build.py read the Speakers table (first two columns), so keep it a plain table.

## Rulings (asked of the user once; options and reasons in docs/decisions.md)

- Anime-fansub style (user ruling 2026-10-20): keep address terms as romaji: nee-chan, onee-san, onii-chan, -chan, Senpai, sensei, honorifics on nicknames (転校生クン = Transfer-kun); family nouns stay English (お姉さんか妹 = older or younger sister). Keep Japanese flavor: honorifics (-kun/-san/-senpai/-sensei), given name first (Tatsuma Hiyuu), anime romanization (Kyouichi, Daigo). Characters address each other as in Japanese (Misato is called by surname, Komaki by given name). Technique names: PS1 English (D28, 2026-12-09, replaces the romanized names of D4). Speaker tags keep the name the Japanese tag uses.
- ネエちゃん / ネーちゃん / お姉ちゃん as a noun for women = "nee-chan(s)", same as the address (user ruling 2026-12-06 in the PS1 repo, its D35; replaces "babes"); オネェ様 = "onee-sama". Shared with both PS1 repos (D24).
- Maria's laugh (user ruling 2026-12-09, D25): フフフ / フフフッ = "Fufufu", フフ = "Fufu", ウフフ = "Ufufu". Maria only: see Laughs.

## Laughs (one table for the NDS, PS1 and Oboro repos; user ruling 2026-12-13, D25/D36)

One spelling per character and kana, identical in all three repos. Count follows the kana roughly; trailing ッ/～ don't count. Mid-sentence laughs are lowercase.

| Who | Japanese | English |
|---|---|---|
| Maria (also 女の声 when it is Maria) | フフフ(ッ) / フフ / ウフフ | Fufufu / Fufu / Ufufu (Maria only) |
| everyone else | ふふ / ふふふ / ふふッ / うふふ | Hee hee (4+ ふ: Hee hee hee) |
| Urami | うふふふ… / うふッ | Hee hee hee (+ one hee per extra ふ) / Hee, |
| Jill | フフフ / ふふふ | Hee hee hee |
| Mizuki (物静かな少年, 水岐の声) | フフフ | Heh heh heh |
| Amano | フフフ | Hee hee hee |
| Fujisaki (亜里沙), Kyouko, others | フフフ | Hee hee (フフフフ: Hee hee hee) |
| Mikado | フフフ / フフ | Heh heh heh / Heh heh |
| anyone | ククク / クク | Heh heh heh / Heh heh |
| Obiwaki, Tony, Sakuma, thugs | ケケ / ケケケ | Keke / Kekeke |
| Komaki, Marie, Takamizawa, Hirasaka, anyone | えへへ / エヘヘ (えへへへ) | Ehehe (Ehehehe) |
| Kyouko | ヘヘヘ | Hehehe |
| Komaki, Kyouko | へへへ (Komaki also ヘヘヘ) | Heh heh (house laugh, NDS 06a17aa ruling; not by kana count) |
| anyone | あはは / あははは | Ahaha / Ahahaha (count kept) |
| Daigo, Inugami, Kyouichi, Amon, Benii, Kirishima, Yukino, Murasame, Narutaki, Kisaragi, Mikado, Akizuki, Mibu, Komaki, Kurosaki, Magatsu | はは / ははは / ハハハ | Haha / Hahaha (joined) |
| Higa, Liu (中国人青年) | はは / ははは / ハハハ | Ha ha / Ha ha ha (spaced) |
| Hodoro, Douma, anyone | ひひ / ひひひ | Hee hee / Hee hee hee (count kept; D38) |
| anyone without a row above (Yukino, Umon, Kyouichi, Shigure, Doushin, thugs...) | へへ(へ) / はッはッ(はッ) / ふっふっ(ふ) | One syllable per kana, spaced: Heh heh (heh) / Ha ha (ha) / Heh heh (heh) (D39-D41) |

## Speakers
Speaker tags as the Japanese tag names them.

| JP | EN |
|---|---|
| 京一 | Kyouichi |
| 杏子 | Kyouko |
| 小蒔 | Komaki |
| 裏密 | Urami |
| マリア | Maria |
| 美里 | Misato |
| 佐久間 | Sakuma |
| 醍醐 | Daigo |
| 受付の女生徒 | Reception Girl |
| 女生徒 | Girl |
| 犬神 | Inugami |
| Ａ子 | Girl A |
| 学生服の男 | Boy in Uniform |
| 不良生徒Ａ | Delinquent A |
| 不良生徒Ｂ | Delinquent B |
| 不良生徒Ａ・Ｂ | Delinquents |
| 男の教師 | Male Teacher |
| 男生徒 | Boy |
| 男生徒Ａ | Student A |
| 男生徒Ｂ | Student B |
| 男生徒Ｃ | Student C |
| 男生徒たち | Boys |
| ガラの悪い男生徒 | Thug |
| 女生徒の声 | Girl's Voice |
| 女生徒Ａ | Girl A |
| 女生徒Ｂ | Girl B |
| 女生徒Ｃ | Girl C |
| 女の声 | Woman's Voice |
| 生徒たち | Students |
| 女の先生 | Female Teacher |
| 最後に並んでいる女生徒 | Last Girl in Line |
| 杏子・小蒔 | Kyouko & Komaki |
| アラン | Alan |
| マリィ | Marie |
| 劉 | Ryuu |
| 壬生 | Mibu |
| 如月 | Kisaragi |
| 御門 | Mikado |
| 本郷 | Hongou |
| 村雨 | Murasame |
| 比良坂 | Hirasaka |
| 紅井 | Akai |
| 紫暮 | Shigure |
| 舞園 | Maizono |
| 芙蓉 | Fuyou |
| 藤咲 | Fujisaki |
| 雛乃 | Hinano |
| 雨紋 | Umon |
| 雪乃 | Yukino |
| 霧島 | Kirishima |
| 高見沢 | Takamizawa |
| 黒崎 | Kurosaki |
| 天野 | Amano |
| 龍山 | Ryuuzan |
| 比嘉 | Higa |
| 鳴瀧 | Narutaki |
| 道心 | Doushin |
| 岩山 | Iwayama |
| 男の声 | Man's Voice |
| 秋月 | Akizuki |
| 朱日 | Akebi |
| さとみ | Satomi |
| 死蝋 | Shirou |
| 莎草 | Sanokusa |
| 水岐 | Mizuki |
| 少女 | Young Girl |
| 頭に響く声 | Inner Voice |
| ジル | Jill |
| 凶津 | Magatsu |
| 八剣 | Yatsurugi |
| 九角 | Kozunu |
| 唐栖 | Karasu |
| 若い男 | Young Man |
| 男 | Man |
| 嵯峨野 | Sagaya |
| 明 | Akira |
| 六道 | Rikudou |
| 来須 | Kurusu |
| 狩夜 | Karuya |
| 少年 | Boy |
| 摩紀 | Maki |
| 帯脇 | Tatewaki |
| 下忍 | Genin |
| 不良Ａ | Thug A |
| 少女の声 | Young Girl's Voice |
| 柳生 | Yagyuu |
| 伊周 | Tomoaki |
| 炎角 | Enkaku |
| 鬼面の男 | Oni-Masked Man |
| 栗色の髪の少女 | Auburn-Haired Girl |
| 田中 | Tanaka |
| 男Ａ | Man A |
| 朋子 | Tomoko |
| 不良Ｂ | Thug B |
| 風角 | Fuukaku |
| 中国人青年 | Chinese Youth |
| 黒髪の少女 | Black-Haired Girl |
| 屋台の男 | Stall Keeper |
| 伊周の影 | Tomoaki's Shadow |
| 隆 | Takashi |
| 男Ｂ | Man B |
| 金髪の男 | Blond Man |
| 老人の声 | Old Man's Voice |
| 少年の声 | Boy's Voice |
| サラ | Sarah |
| 柄の悪い男 | Rough Man |
| 岩角 | Gankaku |
| 雷角 | Raikaku |
| 老人 | Old Man |
| 声 | Voice |
| 水角 | Suikaku |
| 武蔵山 | Musashiyama |
| 活発な少女 | Lively Girl |
| 女性 | Woman |
| 祖父の声 | Grandpa's Voice |
| 青年 | Youth |
| 若頭 | Underboss |
| 刀を持った男 | Man with Sword |
| チンピラＢ | Punk B |
| 若い男教師 | Young Male Teacher |
| 火怒呂 | Hodoro |
| 村の老女 | Old Villager |
| 教祖 | Cult Leader |
| 呼び声 | Calling Voice |
| 人影 | Figure |
| 女子生徒の声 | Schoolgirl's Voice |
| トニー | Tony |
| チンピラＡ | Punk A |
| 物静かな少年 | Quiet Boy |
| 大家 | Landlady |
| 舞園の声 | Maizono's Voice |
| 弦麻 | Genma |
| 導摩 | Douma |
| 若い女 | Young Woman |
| 白服の男 | Man in White |
| 男子生徒の声 | Schoolboy's Voice |
| レッド | Red |
| イワン | Ivan |
| 客家の長老 | Hakka Elder |
| 社長 | President |
| 朱日の声 | Akebi's Voice |
| 不良学生 | Delinquent |
| 不良Ｃ | Thug C |
| 神夷 | Kamui |
| ブラック | Black |
| チンピラＣ | Punk C |
| 警備員 | Guard |
| 若い女性 | Young Lady |
| 水岐の声 | Mizuki's Voice |
| 死蝋の声 | Shirou's Voice |
| 暗殺者Ａ | Assassin A |
| 妙な外国人 | Odd Foreigner |
| ピンク | Pink |
| スーツの女 | Woman in a Suit |
| ＯＬ | Office Lady |
| 話し声 | Voices |
| 舎弟Ｂ | Henchman B |
| 目つきの悪い男 | Shifty-Eyed Man |
| 助手 | Assistant |
| 黒人の少年 | Dark-Skinned Boy |
| 細身の少年 | Thin Boy |
| チンピラＤ | Punk D |
| 部員Ｃ | Member C |
| 道着の男 | Man in a Gi |
| 若い男の声 | Young Man's Voice |
| 老神主 | Old Priest |
| 老女 | Old Woman |
| 細身の男 | Thin Man |
| 漆黒の男 | Man in Black |
| 渦王須 | Kaosu |
| 幼い声 | Small Voice |
| 小蒔の声 | Komaki's Voice |
| 長髪の男 | Long-Haired Man |
| 部員Ｂ | Member B |
| 腐童 | Rot Child |
| 男Ａ・Ｂ | Men A & B |
| 九角の声 | Kozunu's Voice |
| 茶髪の女 | Brown-Haired Woman |
| 色白の少年 | Pale Boy |
| 舎弟Ａ | Henchman A |
| 空から響く声 | Voice from Above |
| 男教師 | Male Teacher |
| 男子学生 | Male Student |
| 暗殺者Ｂ | Assassin B |
| 店のおやじ | Shopkeeper |
| 少年Ａ | Boy A |
| 女教師 | Female Teacher |
| 天狗 | Tengu |
| 亜里沙 | Arisa |
| エル | El |
| アナウンサー | Announcer |
| 部員Ａ | Member A |
| 蛇の怨霊 | Serpent Spirit |
| 英司 | Eiji |
| 若い剣士 | Young Swordsman |
| 舎弟Ｃ | Henchman C |
| 紅井・黒崎 | Akai & Kurosaki |
| 放送委員 | PA Student |
| 拳武館生徒 | Kenbukan Student |
| 別の少年の声 | Another Boy's Voice |
| 京一の声 | Kyouichi's Voice |
| 三人 | The Three |
| チンピラ | Punk |
| 院長 | Director |
| 若い僧 | Young Monk |
| 神代の生徒 | Kamishiro Student |
| 男生徒の声 | Student's Voice |
| 大男 | Big Man |
| 声Ｂ | Voice B |
| 僧服の老人 | Old Monk |
| 部員たち | Members |
| 若い女の声 | Young Woman's Voice |
| 組員Ｂ | Yakuza B |
| 組員Ａ | Yakuza A |
| 深き者たち | Deep Ones |
| 比良坂の声 | Hirasaka's Voice |
| 女性客 | Customer |
| 声Ａ | Voice A |
| 唐栖の声 | Karasu's Voice |
| 中年男 | Middle-Aged Man |
| 不良の声 | Thug's Voice |
| チンピラたち | Punks |
| スタッフ | Staff |
| スーツの男 | Man in a Suit |
| さやか | Sayaka |
| コートの女 | Woman in a Coat |
| 鬼面の女 | Oni-Masked Woman |
| 青年の声 | Young Man's Voice |
| 車椅子の少年 | Boy in Wheelchair |
| 謎の声 | Mysterious Voice |
| 見物人 | Onlooker |
| 本郷の声 | Hongou's Voice |
| 晴明 | Haruaki |
| 岩山の声 | Iwayama's Voice |
| 不気味な声 | Eerie Voice |
| 黒崎・本郷 | Kurosaki & Hongou |
| 部員 | Member |
| 藤咲の声 | Fujisaki's Voice |
| 紫暮×２ | Shigure x2 |
| 紅井・黒崎・本郷 | Akai, Kurosaki & Hongou |
| 着物を着た女 | Woman in Kimono |
| 白髪の老人 | White-haired Old Man |
| 男教師の声 | Male Teacher's Voice |
| 犬神の声 | Inugami's Voice |
| 犬の声 | Dog |
| 水着の少女 | Girl in Swimsuit |
| 怪しい声 | Suspicious Voice |
| 巨大な影 | Giant Shadow |
| 屋台のおやじ | Stall Keeper |
| 少年Ｂ | Boy B |
| 小蒔・杏子 | Komaki & Kyouko |
| 審判 | Referee |
| 女性の声 | Woman's Voice |
| 制服の男 | Man in Uniform |
| 別の男生徒の声 | Another Boy's Voice |
| 別の男 | Another Man |
| 伊周の声 | Tomoaki's Voice |
| 京一・杏子 | Kyouichi & Kyouko |
| 五人衆 | The Five |
| モヒカン男 | Mohawk Man |
| マリアの声 | Maria's Voice |
| 電話の声 | Voice on the Phone |
| 金髪の少女 | Blonde Girl |
| 醍醐の声 | Daigo's Voice |
| 運転手 | Driver |
| 舎弟たち | Henchmen |
| 舎弟 | Henchman |
| 美里の声 | Misato's Voice |
| 組員 | Yakuza |
| 目付きの悪い男 | Shifty-Eyed Man |
| 異形の者 | Twisted One |
| 男生徒Ｄ | Student D |
| 男子生徒 | Schoolboy |
| 生徒 | Student |
| 御門・村雨 | Mikado & Murasame |
| 小蒔・京一 | Komaki & Kyouichi |
| 客 | Customer |
| 女生徒Ｅ | Girl E |
| 女生徒Ｄ | Girl D |
| 剃髪の老人 | Shaven-headed Old Man |
| 別の男の声 | Another Man's Voice |
| 別の下忍 | Another Genin |
| 全員 | Everyone |
| 京一・紫暮 | Kyouichi & Shigure |
| 京一・小蒔 | Kyouichi & Komaki |
| 中年の男 | Middle-aged Man |
| 不良学生Ａ・Ｂ | Delinquents |
| マリイ | Marie |
| チンピラＥ | Punk E |
| ＴＶからの声 | TV Voice |
| ３人 | The Three |
| 看護師 | Nurse |
| 看護師？ | Nurse? |
| 子ども | Child |
| ２を持った男 | Man Holding 2 |
| 弓を持った少女 | Girl with a Bow |
| 紅い髪の男 | Red-Haired Man |
| 黒髪の女 | Black-Haired Woman |
| 比嘉の声 | Higa's Voice |
| スタッフの声 | Staff's Voice |
| 若い僧侶 | Young Monk |
| 幼い子ども | Little Child |
| 妖艶な女 | Bewitching Woman |
| 舞園さやかの声 | Sayaka Maizono's Voice |
| 異形の者たち | Monstrous Beings |
| 背の小さな少年 | Short Boy |

## Terms

| JP | EN | notes |
|---|---|---|
| 緋勇龍麻 | Tatsuma Hiyuu |  |
| 蓬莱寺京一 | Kyouichi Houraiji |  |
| 美里葵 | Aoi Misato |  |
| 醍醐雄矢 | Yuuya Daigo |  |
| 桜井小蒔 | Komaki Sakurai |  |
| 遠野杏子 | Kyouko Tohno |  |
| 裏密ミサ | Misa Urami |  |
| マリア・アルカード | Maria Alucard |  |
| 犬神杜人 | Morihito Inugami |  |
| 佐久間猪三 | Izou Sakuma |  |
| 真神学園 | Magami Academy |  |
| 真神 | Magami |  |
| オカルト研究会 | Occult Research Club | short 霊研/オカルト研 = Occult Club (D14) |
| 真神の快盗ルパン | Magami's Phantom Thief Lupin | Anko's nickname (D14) |
| 新宿 | Shinjuku |  |
| 旧校舎 | Old School Building |  |
| 《力》 | <Power> |  |
| 鬼道 | Kidou | gloss "Kidou (Demon Path)" on first use only (polish.md); a kanji《hiragana》 ruby reading overrides any term (岩角《こいつ》 = "this guy") |
| 龍脈 | Dragon Vein |  |
| 先生 | -sensei | マリア先生 / マリアせんせ = Maria-sensei; bare せんせ = sensei; never Ms./Mr./teach |
| 愛 | Love |  |
| 喜 | Joy |  |
| 悲 | Sorrow |  |
| 怒 | Anger |  |
| 友 | Friendship |  |
| 冷 | Cold |  |
| 悩 | Worry |  |
| 同 | Sympathy |  |
| 生命力 / 行動力 / 攻撃力 / 防御力 / 精神力 | Life / AP / Attack / Defense / Spirit | stat names (PSX EXE) |
| 属性 / ＋属性 / －属性 | Element / + Element / − Element | − = weakness |
| 射界 / 射程 / 範囲 / 吹飛 / 攻撃箇所 | Attack Zone / Range / Area / Knockback / Target Area | technique-table columns |
| 羅刹 / 金剛 / 孔雀 / 祝福 (status) | Rasetsu / Adamant / Peacock / Blessing | tags RAS KON KUJ BLS |
| 見切り技 | evasion technique |  |
| 印象値 | Impression Value |  |
| 援軍 / 倒数 | reinforcements / KOs |  |
| 鬼道衆篇 / 龍脈を守る者篇 / 外伝 | Kidoushuu Arc / Guardians of the Dragon Vein Arc / Side Story |  |
| 新井龍山 / 那雲明 | Ryuuzan Arai / Akira Nagumo |  |
| 炎角 / 岩角 / 雷角 / 風角 / 水角 / 九角 | Enkaku / Gankaku / Raikaku / Fuukaku / Suikaku / Kozunu |  |
| 剣鬼 / 狂犬 / 邪霊 / 亡者 / 鬼火 / 死神 / 盲目の者 | Kenki / Mad Dog / Wicked Spirit / Wraith / Will-o'-Wisp / Reaper / Blind One | enemies |
| Ｒクロイツ学院 | Rosenkreuz Academy |  |
| 陽之盤 / 陰之盤 | Yang Disc / Yin Disc | disc-swap pictures; "(DISC 1)" / "(DISC 2)" kept |
| 毒 石 痺 眠 乱 魅 暗 呪 羅 剛 孔 祝 (battle icons) | PSN PET PAR SLP CNF CHM BLD CRS RAS KON KUJ BLS | 3-letter tags in 32 px cells |
| 天野絵莉 | Eri Amano | journalist |
| 雨紋雷人 | Raito Umon |  |
| 高見沢舞子 | Maiko Takamizawa | nurse |
| 藤咲亜里沙 | Arisa Fujisaki |  |
| 紫暮兵庫 | Hyougo Shigure |  |
| 如月翡翠 | Hisui Kisaragi |  |
| アラン蔵人 | Alan Kuroudo |  |
| 織部雪乃 | Yukino Oribe |  |
| 織部雛乃 | Hinano Oribe |  |
| 織部 | Oribe | 織部神社 = Oribe Shrine |
| マリィ・クレア | Marie Claire |  |
| 紅井猛 | Takeshi Akai | Cosmo Red |
| 黒崎隼人 | Hayato Kurosaki | Cosmo Black |
| 本郷桃香 | Momoka Hongou | Cosmo Pink |
| コスモレンジャー | Cosmo Rangers |  |
| 霧島諸羽 | Moroha Kirishima |  |
| 舞園さやか | Sayaka Maizono |  |
| 劉弦月 | Ryuu Shenyue |  |
| 壬生紅葉 | Kureha Mibu |  |
| 村雨祇孔 | Shikou Murasame |  |
| 御門晴明 | Haruaki Mikado |  |
| 比良坂紗夜 | Sayo Hirasaka |  |
| 岩山たか子 | Takako Iwayama | hospital director |
| 龍山 | Ryuuzan | 龍山先生 = Ryuuzan-sensei |
| 九角天童 | Tendou Kozunu |  |
| 嵯峨野麗司 | Reiji Sagaya |  |
| 唐栖亮一 | Ryouichi Karasu |  |
| 凶津煉児 | Renji Magatsu |  |
| 死蝋影司 | Eiji Shirou |  |
| 水岐涼 | Ryou Mizuki |  |
| 八剣右近 | Ukon Yatsurugi |  |
| 秋月マサキ | Masaki Akizuki |  |
| 帯脇斬己 | Kiriko Tatewaki |  |
| 火怒呂丑光 | Ushimitsu Hodoro |  |
| 阿師谷伊周 | Tomoaki Ashiya |  |
| 六道世羅 | Sera Rikudou |  |
| 柳生宗崇 | Munetaka Yagyuu |  |
| 天后 | Tenkou |  |
| 鬼道衆 | Kidoushuu | the demon clan; not "Demon Path Group" |
| 外法 | Gehou | forbidden arts; "Gehou arts" where clearer |
| 菩薩眼 | Bodhisattva Eye |  |
| 黄龍 | Kouryuu | the Golden Dragon; 黄龍の器 = Vessel of Kouryuu |
| 宿星 | Destiny Star |  |
| 氣 | ki |  |
| 陰陽師 | onmyouji |  |
| 方陣技 | Combo | combo names = PS1 English (EVENT tech): unlock popups in full, skill menu shortened to 10 cells where needed (2026-12-09) |
| 技 (technique names) | PS1 English (D28) | match by Japanese in the PS1 repo's script/tm_ps1.json tech keys; glossary proper nouns stay (Kouryuu, Four Gods names, Hakkei, Kikei, Hisui, Kusanagi, Genjou); 奥義 = "Secret:", 秘拳 = "Secret Fist:", 剣掌 = "Sword Palm", 掌底・発剄 = "Palm Heel: Hakkei", 活剄 = "Huojin", 四神覚醒・X変 = "Four Gods: X", 鳴弦 = "Bowstring:", 式役 = "Familiar:", 式招来 = "Summon:"; skill menu 10 cells: prefix dropped or shortened where the PS1 name does not fit (D28 list); voice subtitles use the full name |
| 拳武館 | Kenbukan |  |
| 神代高 | Kamishiro High |  |
| 鎧扇寺 | Gaisenji | 鎧扇寺高 = Gaisenji High |
| 桜ヶ丘 | Sakuragaoka | 桜ヶ丘中央病院 = Sakuragaoka Central Hospital |
| 増上寺 | Zoujouji Temple |  |
| 新聞部 | Newspaper Club |  |
| 霊研 | Occult Club | 霊研究会; full name オカルト研究会 = Occult Research Club (shared with the NDS project) |
| ルパン (アン子) | Magami's Phantom Thief Lupin | 真神の快盗ルパン (shared with the NDS project) |
| 剣道部 | Kendo Club |  |
| 弓道部 | Archery Club |  |
| レスリング部 | Wrestling Club |  |
| 生徒会 | Student Council |  |
| 蚩尤旗 | Shiyuuki | the comet |
| 客家 | Hakka |  |
| 渋谷 | Shibuya |  |
| 代々木公園 | Yoyogi Park |  |
| 中央公園 | Central Park | 新宿中央公園 = Shinjuku Central Park |
| 如月骨董品店 | Kisaragi Antiques |  |
| ラーメン屋 | ramen shop | 王華 = Ouka (the ramen shop) |
| 鬼 | oni |  |
| アン子 | Anko | Kyouko's nickname |
| 歌舞伎町 | Kabukichou |  |
| 桜井 | Sakurai | 桜井ちゃん = Sakurai-chan |
| 遠野 | Tohno |  |
| 葵 | Aoi | 葵ちゃん = Aoi-chan |
| 魔人学園 | Majin Academy | Umon's nickname for Magami |
| 《念》 | <Will> |  |
| 《力もつ者》 | <Those with Power> | 《もたざる者》 = <Those without> |
| 村正 | Muramasa |  |
| 妖刀 | cursed blade |  |
| 国立博物館 | National Museum |  |
| 日本大刀剣展 | Great Japanese Sword Exhibition |  |
| 日光 | Nikkou | 日光東照宮 = Nikkou Toushouguu; 華厳の滝 = Kegon Falls |
| 八咫烏 | Yatagarasu | also 八咫鴉 |
| 天照大神 | Amaterasu Oomikami |  |
| 天海 | Tenkai |  |
| 墨田区 | Sumida Ward |  |
| 保健室 | nurse's office |  |
| 職員室 | staff room |  |
| 都庁 | City Hall |  |
| 御札 | charm |  |
| 地縛霊 | earthbound spirit |  |
| 総番 | top dog |  |
| 罰ゲーム | penalty game |  |
| ルポライター | freelance reporter |  |
| 未の方角 | the direction of the Sheep |  |
| 乃木大将 | General Nogi | 東郷 = Tougou; 靖国神社 = Yasukuni Shrine |
| 巫女 | shrine maiden |  |
| 龍神 | Dragon God |  |
| 風水 | feng shui | 地相占術 = geomancy |
| 四神 | the Four Gods / Four Gods | 玄武 Genbu, 朱雀 Suzaku, 青龍 Seiryuu, 白虎 Byakko |
| 《塔》 | <Tower> |  |
| 白蛾翁 | Hakuga-ou |  |
| 須佐乃男命 | Susanoo-no-Mikoto | 熊野 = Kumano |
| 諸手上段 | Two-Hand Overhead | technique name (D28) |
| 骨董屋 | antique shop | Kisaragi's |
| 北区 | Kita Ward |  |
| 鬼道五人衆 | Kidou Five | "the Kidou Five" |
| 鬼道門 | Kidou Gate | 《鬼道門》 = <Kidou Gate>; 《門》 = <Gate> |
| 黄泉の門 | Gate of Yomi |  |
| 鬼門 | Demon Gate | 《鬼門》 = <Demon Gate> |
| 《選ばれし者》 | <Chosen One> |  |
| 御屋形様 | my lord | the Five and Genin to Kozunu |
| 瘴気 | miasma |  |
| 妖怪 | yokai | 百鬼夜行 = Hyakki Yakou, the night parade |
| 常世 | the eternal world |  |
| 補習 | remedial class |  |
| 鎌鼬 | kamaitachi | 《鎌鼬》 = <Kamaitachi> |
| 長刀部 | Naginata Club | 師範代 = assistant instructor |
| 電脳研究会 | Computer Club | also 電脳研 |
| 江戸川 | Edogawa |  |
| ジル・ローゼス | Jill Roses | ジル様 = Jill-sama; his 学院 = the institute |
| メフィスト | Mephisto |  |
| 《鍵》 | <Key> | plural <Keys> |
| 宝珠 | orb | also bare 珠 |
| 目黒不動 | Meguro Fudou | 下目黒瀧泉寺 = Ryuusenji Temple in Shimo-Meguro |
| 大田区 | Ota Ward |  |
| ローゼンクロイツ学院 | Rosenkreuz Academy |  |
| 《火走り》 | <Firestarter> |  |
| 千年王国 | Thousand-Year Kingdom |  |
| 《死の天使》 | <the Angel of Death> |  |
| 鉤十字 | swastika | Nazi sense: Hakenkreuz |
| 五色の摩尼 | Five-Color Mani | 五色の宝珠 = Five-Color Orbs; 江戸五色不動 = the Five-Color Fudou of Edo |
| 目白不動 | Mejiro Fudou | 目赤不動 Meaka, 目黄不動 Meki, 目青不動 Meao Fudou |
| 豊島区 | Toshima Ward | 文京区 = Bunkyou Ward; 世田谷区 = Setagaya Ward; 中央区 = Chuuou Ward |
| 五色不動 | Five-Color Fudou | bare 不動 = Fudou temple |
| 白蛾先生 | Hakuga-sensei | Amano's name for Ryuuzan |
| 九角鬼修 | Kishuu Kozunu |  |
| 卑弥呼 | Himiko | 邪馬台国 = Yamatai |
| 安倍晴明 | Abe no Seimei | 陰陽道 = Onmyoudou |
| 修験道 | Shugendou |  |
| 天海大僧正 | the high priest Tenkai |  |
| 《四匹の獣》 | <Four Beasts> | 《細い木》 = <Slender Tree> |
| 《宿星》 | <Destiny Star> | 星宿 = <Seishuku> |
| 第三帝国 | Third Reich | 帝国 = the Empire |
| 影向の松 | Yougou Pine | ruby ようこ゛う = ようごう (゛ is the dakuten); 善養寺 = Zenyouji Temple |
| 新宿通り | Shinjuku-dori |  |
| 覚羅高 | Kagura High | 墨田覚羅高 = Sumida Kagura High |
| 桜塚高校 | Sakurazuka High |  |
| ゆきみヶ原高校 | Yukimigahara High |  |
| 杉並桐生中 | Suginami Kiryuu Junior High | 桐生中 = Kiryuu Junior High |
| 弦城高校 | Genjou High |  |
| 鈴蘭看護学校 | Suzuran Nursing School |  |
| 鎧扇寺学園 | Gaisenji | Gaisenji Academy when it fits |
| 学院長 | Headmaster |  |
| 院長先生 | Director | address "Director", else "the Director" |
| 弘司 | Kouji | Fujisaki's late brother |
| 紗夜 | Sayo | 紗夜ちゃん = Sayo-chan; Sayo to Shirou: 兄さん = Nii-san |
| 品川 | Shinagawa | 品川区 = Shinagawa Ward; しながわ水族館 = Shinagawa Aquarium |
| 杉並 | Suginami |  |
| 港区 | Minato Ward | 芝プール = Shiba Pool |
| 荒川区 | Arakawa Ward |  |
| 目黒区 | Meguro Ward |  |
| 西新宿 | Nishi-Shinjuku | 西新宿署 = Nishi-Shinjuku Police |
| 花園神社 | Hanazono Shrine / Hanazono | bare "Hanazono" only where a 14-letter chat choice can't hold more |
| 白髭公園 | Shirahige Park |  |
| 邪手 | Evil Hand | Magatsu's power |
| 《器》 | <Vessel> | 黄龍の器 = Vessel of Kouryuu |
| ファウスト | Faust | Ｄｒ．ファウスト = Dr. Faust |
| 柳生新陰流 | Yagyuu Shinkage-ryuu |  |
| 京都 | Kyoto |  |
| 金閣寺 | Kinkakuji | caption "Kinkakuji Temple"; 金閣 = the Golden Pavilion; 鏡湖池 = Kyoukochi |
| 仁和寺 | Ninnaji | 竜安寺 = Ryouanji; 二条城 = Nijou Castle; 五重塔 = five-story pagoda |
| 天狗様 | Tengu-sama | bare 天狗 in dialogue = tengu (lowercase, no -san); 鞍馬天狗 = Kurama Tengu; 大天狗 = daitengu |
| 鞍馬寺 | Kurama Temple | 魔王大僧正 = Maou Daisoujou; 多聞天 = Tamonten |
| 魔呪石 | Gamarei stone |  |
| 徐福 | Xu Fu | 秦の始皇帝 = the First Emperor of Qin |
| 帰宅部 | Go-Home Club |  |
| 演劇部 | Drama Club |  |
| 大宇宙高校 | Oozora High | 大宇宙学園 = Oozora Academy (newspaper); 大宇宙戦隊コスモレンジャー = Oozora Sentai, Cosmo Rangers; コスモレッド = Cosmo Red (Black, Pink, Green) |
| 青山霊園 | Aoyama Cemetery |  |
| 風紀委員 | Discipline Committee | newspaper |
| 全国高校総合体育大会 | Inter-High Games | インターハイ = Inter-High |
| 真神戦隊 | Magami Sentai |  |
| 練馬 | Nerima |  |
| 中野 | Nakano | さぎもり高 = Sagimori High |
| 鳳銘高校 | Houmei High |  |
| 池袋 | Ikebukuro | 豊島区 = Toshima Ward |
| 平成の歌姫 | Heisei Diva |  |
| 憑依師 | possessor | lowercase; 憑き物 = tsukimono |
| サンシャイン通り | Sunshine Street | 池袋東口 = Ikebukuro East Exit; 池袋大橋 = Ikebukuro Oohashi Bridge |
| 南池袋公園 | Minami-Ikebukuro Park | 東池袋中央公園 = East Ikebukuro Central Park |
| 雑司ヶ谷霊園 | Zoushigaya Cemetery | 護国寺 = Gokokuji |
| 狗狸沼高校 | Kurinuma High |  |
| 華月高 | Kagetsu High | 台東区 = Taitou Ward |
| 東京拘置所 | Sugamo Prison | ruby スガモプリズン |
| 拳武館 | Kenbukan | no "the"; 拳武館高校 = Kenbukan High; 局中法度 = Kyokuchuu Hatto |
| 副館長 | Vice-Master | Kenbukan; 館長 = the Master |
| 鬼剄 | Kikei | 発剄 = hakkei; 剄 = kei; 活剄 = Huojin |
| 武蔵山 | Musashiyama | 武蔵山太一 = Taichi Musashiyama |
| 帝釈天 | Taishakuten | 芝又帝釈天 = Shibamata Taishakuten; 葛飾 = Katsushika; 刑場 = execution grounds |
| 清蓮学院 | Seiren Academy |  |
| 呪符 | talisman | 御札 = charm; お守り = good-luck charm |
| 新撰組 | Shinsengumi |  |
| 晴明様 | Haruaki / Seimei | Fuyou's 晴明様 = Haruaki-sama (Mikado); Mikado's own 晴明様 = Lord Seimei (his ancestor) |
| 蘆屋道満 | Douman Ashiya | 道満様 = Lord Douman; 阿師谷 = Ashiya; 阿師谷導摩 = Douma Ashiya |
| 十二神将 | Twelve Heavenly Generals / 12 Heavenly Generals | 神将 = Heavenly Generals |
| オカマ | queen | Tomoaki; no "drag" |
| 綱護高校 | Tsunamori High | 江東区 = Koutou Ward; 富岡八幡宮 = Tomioka Hachimangu |
| 皇神 | Sumegami | ruby すめがみ; 千代田皇神 = Chiyoda Sumegami |
| 封龍 | Fonglong | ruby フォンロン; 客家封龍 = Hakka Fonglong |
| 弦麻 | Genma | hero's father; 弦麻殿 = Genma-dono |
| 楢崎道心 | Doushin Narasaki | 道心先生 = Doushin-sensei |
| 凶星 | Evil Star | 《凶星の者》 = <Bearer of the Evil Star>; 魔星 = Demon Star |
| 龍命の塔 | Tower of Ryuumei |  |
| 式神 | shikigami | 依代 = host |
| 日比谷公園 | Hibiya Park | 千代田区 = Chiyoda Ward; 浜離宮恩寵庭園 = Hama-rikyuu Gardens |
| 伊賦夜坂 | Ifuya Slope |  |
| 黄龍の穴 | Kouryuu's Lair | 龍穴 = dragon lair; 《龍穴》 = <Dragon's Lair> |
| 東京都庁 | City Hall | 新東京都庁舎 = the new City Hall; 都庁 = City Hall |
| 言霊 | kotodama | 《言霊》 = <Kotodama> |
| 寛永寺 | Kan'eiji | 東叡山 = Mount Touei; 比叡山 = Mount Hiei |
| 花札 | hanafuda | 五光 = Five Brights; 四光 = Four Brights; コイコイ = Koi-koi |
| ヤマタノオロチ | Yamata no Orochi | bare オロチ / 大蛇«オロチ» = Orochi; クシナダ = Kushinada; スサノオ = Susanoo |
| 諸羽 | Moroha | 霧島っちゃん (Tatewaki) = Kirishima-chan |
| 黒逆十字会 | Black Inverted Cross Society | its サバト = Sabbath; 熾天使ルシフェル = the seraph Lucifel |
| 妖閉空間 | Youhei Space | 妖«あやかし» = ayakashi |
| 時逆の迷宮 | Labyrinth of Reversed Time | 六道輪廻 = the Six Paths of rebirth |
| 陰の器 | Vessel of Shadow | 《陰の器》 = <Vessel of Shadow>; 《陽の器》 = <Vessel of Light> |
| 天龍院 | Tenryuuin | 天龍院高校 = Tenryuuin High |
| 上野 | Ueno | 上野寛永寺 = Kan'eiji Temple, Ueno |
| 恐怖の大王 | King of Terror | Nostradamus; 対の塔 = twin towers |
| 品川公園 | Shinagawa Park |  |
| 新宿駅東口 | Shinjuku Station East Exit | 新宿駅西口 = Shinjuku West Exit |
| 逢魔ヶ淵高校 | Oumagafuchi High |  |
| 拳 / 剄 / 武器 / 術 / 飛 (technique type) | Fist / Kei / Weapon / Art / Projectile | guide technique tables |
| 回 / 状 (technique element) | Recovery / Status Recovery | guide abbreviations |
| 凍 / 氷 / 吸 / 気 / 雷 / 闇 / 光 (element) | Freeze / Freeze / Drain / Ki / Thunder / Darkness / Light |  |
| 援軍 / 編成画面 | reinforcements / Team screen | EXE |
| 倒数 | KOs | EXE |
| 鬼道衆篇 / 龍脈を守る者篇 | Kidoushuu Arc / Guardians of the Dragon Vein Arc | guide sections; 第N章 = Section N, 第N話 = Chapter N |
| 外伝 | Side Story | bgtext |
| 新井龍山 | Ryuuzan Arai |  |
| 那雲明 / 那雲摩紀 | Akira Nagumo / Maki Nagumo |  |
| 剣鬼 / 狂犬 / 邪霊 / 亡者 / 鬼火 / 死神 | Kenki / Mad Dog / Wicked Spirit / Wraith / Will-o'-Wisp / Reaper | enemies, EVENT |
| 盲目の者 / 式鬼 / 式鴉 / 獣憑き | Blind One / Shiki Oni / Shiki Crow / the beast-possessed | enemies |
| 体育館裏 / 夢の砂漠 / 異空間 / 地下生物研究所 | Behind the Gym / Desert of Dreams / Void / Underground Bio Lab | battle maps |
| 等々力不動尊境内 / 富岡八幡宮境内 | Todoroki Fudou Grounds / Tomioka Hachimangu Grounds |  |
| 結界 | barrier | EXE menu uses "Ward" |
| ダーリン | Darling | Takamizawa to the hero (NDS s170) |
| 浄火《ニードファイア》 | <Need-fire> |  |
| 鬼勁 | Kikei |  |
| 静姫 | Princess Shizu |  |
| 霊銃 | spirit gun |  |
| 若《わか》 (Kidoushuu's lord) | the young lord |  |
| 五色の方陣 | Five-Color formation | chat |
| 八つ橋 | yatsuhashi |  |
| 氷の男《アイスマン》 / 冷血女《れいけつおんな》 | <Iceman> / <Cold-Blooded Woman> | Kisaragi's and Akebi's labels (s166); keep them apart |
| 飛水流 | the Hisui clan | Hisui-ryuu where a school name is needed |
| 御神体 | sacred object |  |
| 陰陽五行の大極 | the Great Pole of Yin-Yang | combo chant |
| 呪言降霊陣 | Spell Seance Circle | combo (PS1 name) |
| 六芒魔法陣 | Hexagram Magic Circle | combo; skill menu "Hexagram Circle" (10-cell field) |
| 黒帝水龍印 / 赤帝火龍符 | Black Emperor Water Dragon Seal / Red Emperor Fire Dragon Charm | combo |
| エロイムエッサイム | Eloim Essaim |  |
| 火之迦具土 | Kagutsuchi |  |
| 仁義礼智忠信孝悌 (Satomi virtues, combo) | Benevolence, Justice, Courtesy, Wisdom, Loyalty, Faith, Piety, Brotherhood |  |
| 九天応元雷声普化天尊《…らいていよ》 / 雷帝 | Thunder Emperor | Liu's chant (s092, s094); 雷公 = Thunder Duke, 雷母 = Thunder Mother; "your", not "thine" (kp1 playtest) |
| 卒業アルバム | yearbook | kp1 playtest |
| 桜ヶ丘中央病院 | Sakuragaoka Central Hospital | captions too (28 chars fit); "Sakuragaoka Hospital Lobby" keeps the short form |
| 真神学園高校 (battle banners) | Magami Academy |  |
| 関東 | Kantou |  |
| 魔星 (lowercase use) | Demon Star | always capitalized, like Evil Star / Destiny Star |
