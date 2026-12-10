# Changelog

All notable changes to this project are documented here.

## [1.4.7] - 2026-12-10

### Fixed — 虚拟机 / 无 Media Foundation 环境无法播放
- 报错 `MediaEngine error ... 激活创建 mediasink 失败` 时，新增**兼容模式播放**：
  用 PyAV 解码成 PCM WAV，通过 winmm（`winsound`）播放，完全不依赖 Media Foundation。
- 精听与模考都会在首选播放器失败后自动切到兼容模式；进度/循环由事件循环线程轮询驱动，
  不会出现「一直 00:00」的卡死。
- 兼容模式下提示「播放中 · 兼容模式」，仍可调速、循环、跳段（由解码参数实现）。
- 若系统确实没有任何音频输出设备，会提示检查虚拟机声卡设置。
## [1.4.6] - 2026-12-10

### Fixed 鈥?瀹夎鍚庢彁绀恒€岃瘑鍒ā鍨嬫枃浠剁己澶便€?- 瀹夎鍖咃紙Inno Setup锛夌幇鍦ㄤ細鎶?`models\faster-whisper-base.en` 涓€骞跺畨瑁呭埌绋嬪簭鐩綍锛?  `bundled_model_dir()` 鑳芥寜 `exe 鍚岀骇 models/` 鎵惧埌妯″瀷锛涢噸瑁呭嵆鍙仮澶嶏紝鏃犻渶鑱旂綉銆?- `installer/make-installer.ps1` 澧炲姞鍓嶇疆妫€鏌ワ細`dist\models` 缂哄け鏃剁洿鎺ュけ璐ワ紝閬垮厤鍐嶄骇鍑?  銆屼笉鍚ā鍨嬨€嶇殑瀹夎鍖呫€?## [1.4.5] - 2026-12-10

### Fixed 閳?缁儳鎯夐幘顓熸杹閵嗗本鐗稿蹇涙晩鐠囶垬鈧? 閸椻€茬秶娑撳秵鎸?- 閺傛澘顤冪紒鐔剁閹绢厽鏂佺仦?`cetapp/audio_playback.py`閿涙艾鍘涢悽?PyAV 鐠囪崵婀＄€圭偛顔愰崳?缂傛牜鐖滈敍灞藉晙娴溿倗绮伴幘顓熸杹閸ｎ煉绱?  閹绢厽鏂佹稉宥呭晙闂冭顢ｇ粵澶婄窡 `Audio.play()` 鏉╂柨娲栭敍鍫ｎ嚉鐠嬪啰鏁ら崷銊╁劥閸掑棛骞嗘晶鍐х瑓濮橀晲绗夋潻鏂挎礀閿涘绱濋弨閫涜礋閻劍鎸遍弨鎯ф珤
  閻?state/position 娴滃娆㈢涵顔款吇瀹告彃绱戞慨瀣尡閺€鎾呯礉瑜拌绨冲☉鍫ユ珟閵嗗瞼鍋ｆ稉鈧稉瀣皑閸椻€茬秶/鐠囶垱濮ら弽鐓庣础闁挎瑨顕ら妴宥冣偓?- 閹绢厽鏂佹径杈Е閼奉亜濮╂潪顒傜垳閸忔粌绨抽敍姘辨暏 PyAV 鐟欙絿鐖滈幋?PCM WAV閿涘牏绱︾€涙ü绨弫鐗堝祦閻╊喖缍嶉敍澶婃倵闁插秷鐦稉鈧▎鈽呯礉WAV 閺?  濡楀矂娼伴幘顓熸杹閸ｃ劌绻€閻掕埖鏁幐浣烘畱閺嶇厧绱￠敍娑樸亼鐠愩儲妞傜紒娆忓毉閸欘垱鎼锋担婊呮畱娑擃厽鏋冮幓鎰仛閿涘牆鎯堥惇鐔风杽缂傛牜鐖滈妴渚€鍣伴弽椋庡芳閵嗕焦妞傞梹鍖＄礆閵?- 缁儳鎯夋い鍨煀婢х偑鈧矂鐓舵０鎴ｇ槚閺傤厹鈧稄绱濇径杈Е閺冭泛褰查惄瀛樺复閻鍩岄弬鍥︽鐠侯垰绶為妴浣割啇閸?缂傛牜鐖滈妴渚€鍣伴弽椋庡芳閵嗕焦妞傞梹瑁も偓?- 娣囶喖顦?`_ensure_audio`/`_play_async` 閺冄冪杽閻滀即鍣烽惃鍕尡閺€鎯ф珤婢跺秶鏁ゆ稉搴ｅЦ閹胶鐝甸幀渚€妫舵０妯糕偓?- 閹垹顦?`--self-check` 閸忋儱褰涢敍灞惧ⅵ閸栧懍楠囬悧鈺佸讲閸?CI 娑擃叀鍤滃Λ鈧崗銊╁劥鏉╂劘顢戦弮鏈电贩鐠ф牓鈧?
## [1.4.1] - 2026-12-08

### Changed 闁?闁告劕鎳愰悿鍡欐嫚瀹ュ懐姘ㄩ柟纰樻櫅閸樻牠鎳涢崘鑼殮闁轰焦娼欓妵鍥╃棯閼奸娼愭俊?
- **缂佸倽宕甸崵搴ｆ嫚瀹ュ懐姘ㄩ柛銉︾〒妤?1842 闁?4031 閻犲洤绋勭槐婵嬪礂椤撶娀鐛?1350 闁?2605 閻?*闁挎稑鐗嗛幃搴ｆ媼閿涘嫬顔?6.6k 閻犲洤绉靛顖炴晬婢舵稓绐?  - 闁轰胶澧楀畵浣糕攦閹板墎绐梉ECDICT](https://github.com/skywind3000/ECDICT)闁挎稑婀T闁挎稑顦懙鎴犳暜?`cet4`/`cet6`
    濠㈠爢鍛牚闁哄秴娲ㄩ鐑芥儍閸曨喚妲ら柡澶嗘缁辨繈宕ｉ弽褍寰撻梻濠呮珪閻?閻犲洤绉甸埀?濞戞搩鍘介弸鍐煂婵犱胶鐤呴悗娑欘殕椤斿矂鏁?  - 閻庢稒锕㈤崳娲冀缁嬭法濡囬悹鍥хТ缁ㄩ亶鏁嶉崸鐧箊u-cet-express 闁告艾鏈花?1842/1350闁?*闁告鍠愰悧杈ㄧ┍濠靛牊娈?*闁炽儲鏌￠埀顒佹閻︽繈寮界涵鍛Г缂傚倵鍋撻柕?    濞戞挸顭烽。浠嬪Υ娓氣偓閻濐喗锛?濞戞搩鍙冮。?濞达絽閰ｉ。鑸碉紣閹寸娀鐛撳☉鎾冲濡箓寮垫径瀣瑩閹兼潙绻愰崣蹇涙焾閵娿倗鐟濋柛娆愶公缁辨繈濡村畝鍕蒋濡増鍨奸惁?1500闁靛棗绉撮閬嶅礄閾忓湱娉㈤柡瀣矆缁楀宕ｅ鍫㈠耿
  - 闁哄倹婢橀·鍐╁緞瑜忕紙鎵嫚瀹ュ鏆ョ紒鐙欏嫮鍨奸柕鍡楄嫰閵囧洨鐥仦鍌楀亾瀹ュ繒绀夐柟鐑樺笒缁參宕楀鍐亢闁革负鍔嬬紞鍡橈紣閹存粎顓洪柛姘嚱缁辨瑦绋夊鍡楃毃闁告濞€閻濐喗锛愰幋鐑嗘阜闁挎稑顧€缁辨繈寮婚妷銊фГ濡?    鐎垫媽濮ら悥锝咁潰閿濆懐鍩楅柡鍕⒔閵囨岸鏁嶅☉妯哄綃缂佺嫏鍕厐濠⒀呭仩閻︽繂顔忛幓鎺嶇驳閻犳亽鍔庢鍥储婵犳艾娅㈤柨娑樼墔缁楀矂宕跺☉姘剁崜闂佹彃绉撮ˇ鏌ユ嚀閸涱剛鐟濋梺鎻掔Т椤︽彃菐鐠囨彃顫ｉ柨娑橆檧缁?  - 閻犲洤绉靛顖炲礃閸涱厼绠甸梺鎻掔У閻楀孩顨ュ畝鍕ㄥ亾濮樺磭绠栭柨娑樼墕閵囧洨浜歌箛鎾虫櫢濞戞挸绉甸弲閬嶅箛閻曞倻绀嗛柨娑樼焸閸ｅ瓨绋婃径濠傛暥闁汇劌瀚ˇ璺ㄦ偘?閻庢稒顨婂鐗堟姜椤戣法鐤呯€瑰憡褰冪敮鍥嵁閻愯В鍋?
## [1.4.0] - 2026-12-08

### Changed 闁?AI 閻犲鍟伴弫銈夊矗瀹€鍕ㄥ亾濮樻湹澹曢柨娑欒壘椤曢亶宕?閻熸瑱绲鹃悗?闂佹寧鐟╅。?閻犲洤瀚崹搴☆嚕瑜版巻鍋撴径瀣仴婵℃妫寸槐姗砮leAgent vs 濠㈣埖鐗犻崕?AI闁?
- **闂侇偅宀告禍楣冩焻婢跺顏ユ俊?*闁挎稑鐗婇弻?`channel.py`闁挎稑顧€缁辨壆鈧數鍘ч崣鍡欐嫚閺囩偛绁归柕鍡曟祰閻︻垶宕￠悿顖呮帡寮搁幇鈹惧亾娓氣偓閺佸﹥锛愬Ο铏圭Ш缂佸墽鍋ㄩ埀顑挎濮橈箓宕?  閻犲洤瀚崹搴ㄦ晬閸繂鏅稿ù?缂傚牊妲掗惁褔鏁嶆径濠冪＝缂侇偅妲掗惃鐔兼偨閵娧呭煚濞戞挴鍋撻柛蹇撶墕閼村﹪濡村畝鍕ㄥ亾婢跺顏ュ璺哄閹﹪寮悷鎵闁靛棗绉埀顒佹煛閳?  - **TeleAgent 濠㈣泛瀚幃濠囨晬閸喎鑵归柤鑺ュ姧缁辨繈姊捐箛鏃€顦ч柛娆樺灣閺併倝鏁?*闁挎稒纰嶉柈銊╂偨閵娿儱鏂ф俊妞煎劜閺岀喎顕ｈ箛銉х闁解偓?pending 濞寸姾顕ф慨?    闁?闁煎浜滄慨鈺呭船閵堝鏅悗骞垮灪閸╂稓绮?闁?閻熸瑱绠戣ぐ鍌滄嫚椤撱埄鏆曞┑澶樺亜婢光偓閻犳劕鐡ㄥ姗€鏁嶇仦鐣岀┛閻庝絻鍋愰惌妯兼嫻閺夋垵绲洪梺顐＄筏缁辨岸鏁嶅畝鍐炬斀濞戞捁妗ㄧ粭澶愬矗濮楀牏骞?  - **濠㈣埖鐗犻崕鎾煀瀹ュ洨鏋?AI 濠㈣泛瀚幃?*闁挎稒鐡眡e 闁告劕鎳愰悿?AI 闂佺偓宕橀惌楣冩晬?*AI 闁哄牜浜崢銈囩磾椤旇姤顦ч梺顐㈩樀閵嗗秶绱旈鍙ョ礂**
    闁挎稑鐗忔导鍡涘及?+闁靛棗鏈﹢顓㈡煀瀹ュ洨鏋傞柕鍡楃Т缁愭﹢寮?+闁靛棗鑻獮鎾绘煀瀹ュ洨鏋?AI闁靛棗绉电€垫粓鏌﹂鍡欑闁?- **閻庣數鍘ч崣鍡涙煣閹规劗鐔呴柡鈧ぐ鎺嗗亾?*闁挎稑娼塿iews/import_paper.py` + `pdf_import.py`闁挎稑顧€缁?  - 闁告帞濞€濞?闁哄牜鍓欏﹢瀵告喆閸曨偄鐏熺€殿喗娲橀幖鍛婂濡搫甯?闁汇劌瀚扮划顖滄媼閵堝拋鍤ら柛蹇嬪劥閻儳顕ラ崟鍓佺`build_imported_paper` 闁哄倹婢橀·?    `use_rules` 闁告瑥鍊归弳鐔兼晬鐏炵瓔鍤ら柛蹇嬪劦閵嗗宕堕崫鍕毎濞?`False`闁挎稒绋掕啯闁秆勩仦缁楀矂宕￠弴鐔恒偞濞ｅ洦绻勯弳鈧〒?CLI 闁煎浜濋ˉ鍛存晬婢舵稓骞?  - 闂?TeleAgent闁挎稒鐡猒import_via_teleagent` 缂佹柨顑呭畵鍡涙媰閼恒儖澶嬬鐠囨彃顫?闁哥偑鍊濋崯?婵℃ぜ鍎辩槐鈺冣偓鐢靛帶閼村﹦绮?    闁挎稑鐗嗛幆?done 閺夌儐鍠涢妤呮嚊椤忓嫬袟闁稿繈鍎辩花閬嶆晬婢舵稓骞?  - 闂侇偄顦ˇ濠氭焾?AI闁挎稒淇洪摂?pypdf 闁圭粯鍔曡ぐ?+ 閻熸瑥妫滈～?OCR + `parse_cet_text` + AI 缂佹稒姊归、?
    閻熸瑱绲鹃悗?闁肩厧鍟弸鍐╂櫠閻愭彃绻侀柨?*濠㈡儼绮剧憴锔界▔瀹ュ懎鏅欓柤濂変簻婵晠鎷冮懞銉?*闁挎稑鏈ぐ浣虹矆閻戞ɑ鏆梺?TeleAgent闁?- **濞存嚎鍊曞畵搴ｆ嫚閸曨偄鐎婚柡鈧ぐ鎺嗗亾?*闁挎稑娼塿iews/paper_exam.py`闁挎稑顧€缁辨壆娑甸娆惧悋濞存嚎鍊曞畵搴㈢▔閺冣偓濠€浣圭▔閺勫浚娼庡Λ鐗埫肩紞鏃傜驳閺冣偓濡?  鐎殿喖缍婇埀顒佸哺娴滄儳顩奸崱顓犲耿TeleAgent=閻犲洤瀚崹搴㈢鐠囨彃顫ら柦鈧懞銉嬪鏁嶉崼鐔告嫳閺夌儐鍠楀▓蹇曟媼?0 闁告帒妫寸槐婵嬪礃濞嗗繑绀€闁煎浜滄慨鈺呭触閸繆瀚欓柨娑橆檧缁?  濠㈣埖鐗犻崕?AI=闁哄牜鍓氬┃鈧?15 闁告帒妫楅崺妤冩嫚閸曨偄鐎婚柨娑樼墕瀹曠喐锛愬Ο鎭掍杭閻犳劑鍎扮划娑㈡嚊椤忓嫬袟閺夌儐鍓氳棢闁稿繑绮岀花鎶芥晬婢舵稓骞㈤悺鎺戞噺濡炲倿鎳涢鍕楀ù婧垮€曞畵?  濞ｅ洦绻冪€垫棃鎳涢鍕楁俊顖椻偓宕囩闁挎稑婀廔 闁告瑯鍨抽弫銈夊焼閹垫€氶柨娑樿嫰閹線宕氬▎鎴炵函闁规亽鍎撮幆銈咁浖閵夘垳绀嗛柨娑欑⊕濡倖绋夐弰蹇ｆ綆濡増眉缁楀顕ｇ憴鍕垫敱闁?- **閻犲洦娲栧畵搴ｆ喆閿濆棛鈧?闂佹寧鐟╅。鍊熴亹閹烘梹鎹堥柡鈧ぐ鎺嗗亾?*闁挎稑娼塸aper_exam.py` + `wrongbook.py` +
  闁?`ai_notes.py`闁挎稑顧€缁变即鏌呮径濠庢▎闂?AI 闁哄啫澧庨弫閬嶅嫉椤掍焦绨?AI 闁烩晛鐡ㄧ敮鎾偨閻旂鐏?Markdown 闁硅翰鍎遍幉锟犳晬?  閻庢稒锚閸?`notes/`闁挎稑鐗呯粭宀勫箮閳ь剟鎳楅懞銉嬪绂嶈婢у潡宕ョ仦鍓р偓顖炴晬鐏炴儳袚闁告稑锕妴澶愬础閾忣偅顦ч柛娆樺灥椤曚即鏁嶇€瑰碃enerated_by`=
  濠㈣埖鐗犻崕鎾煀瀹ュ洨鏋?AI闁挎稑顦埀?
### Changed 闁?闁告帗甯熼惁婵堢礄閺勫繒妲柡鈧柅娑滅濮捬呭У閻栵綁姊介崟顔剧閻忓繐绻掗悰銉╂晬閸粎鐭屽鑸电墵閸?AI闁?
- `app.py`闁挎稒宀搁埀顒€顦懙鎴﹀棘閸ャ劍鎷遍柛姘凹缁楀宕樺鍛板墾闁稿繈鍔岄惈?BottomSheet闁挎稑鏈弫鍏肩▔?**overlay 婵炴惌鍠栭惇鎵焊韫囨洜宕?*闁?  `Win32 GetCursorPos + ScreenToClient + GetDpiForWindow` 闁告瑦鐗犵槐鍫曞冀閸ヮ兘鍋撻弰蹇曞竼闁秆勫姈閻?  閻庤鐭紞鍛存晬閸絿鐝剁紓鍌涱焾閸ゆ粓宕濋妸銉ｄ粴闁告瑦鐗槐婵嬫?Windows/闁规亽鍨虹粊瀛樺緞鏉堫偉袝闂侇偀鍋撻柛銉у仧閻涖儵宕ｉ敐鍕幀闂侇噮鐓夌槐姘舵晬濮规 闁哄牜浜崢銈囩磾椤斿吋韬悘蹇撶箳閻?  闁告劕鎳愮划浼村礄閹巻鍋撶仦钘夌闂佹澘绉堕悿?AI闁靛棗绉撮崣鍡涘矗閿濆繒骞㈢紓鍫熸閻ρ勫緞鏉堫偉袝閻忓繐绻掗悰銉╁礃閸涱喖袚闂佹寧鐟辩槐?0 缂佸甯楀Λ銈夊箼瀹ュ嫮绋婇柤濂変簻婵晠宕楅幎鑺ワ紨闁?  闁挎稑鐗嗛崙锛勨偓鍦仦缁?Flet 1.0.5 `page.overlay` + `Container(left/top)` 缂備焦绻傞顔锯偓瑙勭煯缂嶅懘鎮介悢鍛婃珡闁靛棗鍋婄槐?
### Added 闁?闁哄被鍎撮惁婵嬫晬閸繍鍔呭☉鏃傚█閵嗗绮鈧ú鎾斥枔绾板绀? 閻犲洤绉寸花杈┾偓鐢靛帶閸?
- **闁告劕鎳愰悿鍡涘炊濞戞ê褰嬬紒鐙欏棛妲ら幖?*闁挎稑鐗婇弻?`cetapp/vocab.py` + `assets/vocab/*.csv`闁挎稑顧€缁?  CET4 1842 閻?/ CET6 1350 閻犲洤绋勭槐娆撳触椤愶妇鍙鹃柡?閻犲洤绉甸埀?闂佹彃锕ｇ粻?閻犲洤绉甸悧瀵告嫚瀹ュ洨纾?濞戞挸顭烽。?濡増鍨规鍥晬婢舵稓绀?  闁稿繈鍔庨‖鍥╃棯閸栵紕骞SV 濞?sjzu-cet-express 闁瑰灈鍋撻柤瀹犳閹挸鈹冮幇鈹惧亾?- **闁哄被鍎撮惁婵嬪礆閸℃﹩鍞?*闁挎稑鐗婇弻?`views/dictionary.py`闁挎稑鑻鐔哥▕閻樻眹鈧寮弶娆炬澔闁靛棗鏈悡锛勬嫚瀹ュ啠鍋撳蹇曠闁?  闁告挸绉剁槐鎴︽嚂閺冣偓閸忓倿骞栧鍛亶 闁?閻犲洤绉靛顖炲础閳藉懐绀勫Λ鐗堝灩妤?缂佺嫏鍐ㄧ劶鐎垫媽濮ら悥锝夊Υ娓氣偓閸ｅ瓨绋婃径鍫氬亾娴ｇ晫妲ら柡宥呯畭閳ь兛妞掔€靛本锛愬鍫㈢闁?闁告梻濮撮崣鍡涘础閺囷紕妲ら柡鍫墾缁?  闁靛棗鐡慖 濞撴艾顑呰ぐ鐐寸▔鎼淬垺鐑﹂柣銏㈠枙閻︽繈濡村蹇曠闁?`ai_agent.word_details`闁挎稑濂旈懙鎴︽嚐閸欐浼愰柛?婵炴彃澧介弫鎾舵嫚瀹ュ棙顥戦柨娑橆檧缁?  AI 闁哄牜浜崢銈囩磾椤旇姤顦ч柟绋款樀閹稿磭绱旈鍙ョ礂妤犵偠娉涚槐鈺冣偓浣冨椤旀洜绱旈琛″亾?- **閻犲洤绉寸花杈┾偓鐢靛帶閸?*闁挎稑鐗嗗畷鐔烘嫚瀹ュ棙鎷卞銈囧仯閳ь剙鐭侀惁婵囨償閹炬剚鍤ら柛鎴炰航閳ь剙绉疯ぐ宥夊础閺囶亞绀嗛柨娑欒壘椤曢亶宕欓悜妯侯暡闁哄牆顦ú鎾剁棯?闁稿浚鍘炬鍥础閺囷紕妲?  闁?842/1350闁挎稑顦埀顑跨濞叉挾鐥閻濐喗锛愰幋锝囨Г 1500闁靛棔绀侀崣姘辩棯瑜旈悵顔斤紣閹达絿妲?1500闁挎稑鐗撻悵顔斤紣閹存粎鍠橀柛蹇撶墕瑜板洨鎼?1500闁?  闁稿浚鍘炬鍥礂閵娾晛娅?1350闁挎稑顧€缁辩洩TF-8-BOM CSV 闁?`<闁轰胶澧楀畵渚€鎯勯鑲╃Э>/exports/`闁挎稑鑻閬嶅礄閸濆嫭鍊甸柤濂変簻婵晠骞嶉幘宕囩；闁?
### Fixed

- Flet 1.0.5 闁稿繒鍘ч鎰版晬濮濇瓍opupMenuItem` 闂傚洠鍋撻柣?`content=`闁挎稑鐗呯粭澶愬绩椤栨稑鐦?`child`/`text`闁挎稑顦埀?
## [1.3.0] - 2026-12-08

### Added 闁?閻犱礁澧介悿鍡欏寲閼姐倗鍩?/ 闁搞儳鍋為弫鍦博?/ PDF 閻庣數鍘ч崵?/ 闁兼槒顫夐悘澶嬵槹鎼淬劌娅㈤悹浣瑰礃椤撴悂鏁嶉崼婵嗩潬闁煎厖绮欏ù鍌炲礆閻樿櫕鏆柨?
- **閻犱焦宕橀鍝ュ寲閼姐倗鍩犻梺鎻掔У閻庮垶鏁嶉崷鎼峱le 缂佺姭鍋撶紒鎾呯畵椤ユ捇鏁?*闁挎稒鐡猼heme.py` 闂佹彃绉撮崯鎾寸▔閹巻鍋撶仦鐐仧濞寸姰鍊楁晶婵嬪Υ瀹ュ棛浠搁柡?闁炽儲鏌￠埀?  濞寸姰鍊楁晶婵囨交閹邦垼鏀介柡鍐硾瑜版煡骞戦～顔剧`apply()` 闁硅泛锕ラ弻濠囨嚌閸欏绶查柛姘湰椤掔偤宕樺▎蹇旂闁圭鍋撻柡鍫濐槸閸戯繝宕濋悩鐑樼グ閻熸瑥妫楀ù妯何熼垾铏仴闁?  闁瑰箍鍨奸崑鍡涘础閾忣偅顦ч柣銏㈠枑閺呫儵濡存担瑙勶骏闂傚洠鍋撻梺鎻掔Т閹酣濡撮崒娑氥偓闁?婵烇綀绮炬竟濠囧矗鐏炶壈鍘柟顑棗顥忛柡?閼?6 缂備礁瀚杈╂嫬閸愵厼顥忛柨?  缂佺虎鍨垫竟濠囨?+ hairline 闁告帒妫楁竟?+ iOS 缂侇垵宕电划娲嚌閼碱剚鐣遍柡鍌涘缁秵绂掔捄渚▎閻熸瑥鍋婄槐娆撳箰婢舵劖灏?閻庝絻澹堥崺?闁告绱曟晶?
  闁告帒妫欓宀勫箳瑜屽▎銏ゅ礂閵娾晛鍔ラ梺鎻掔Ф缁垶鏁嶆径娑氱缂佹劖顨呰ぐ娑㈠冀閸ヮ剦鏆柡宥呯箺缁愶繝姊捐箛鏃€顫栭柡鍡樸仠閳?- **閻犱礁澧介悿鍡欏寲閼姐倗鍩犻柨娑樼墛閺屽﹥銇勯悽鍛婃〃闁?*闁挎稒鑹鹃ˇ鑽ゆ喆閸屾丹浣割嚕韫囥儳绀勬繛鏉戞嚀婢?婵烇綀绮炬竟濠囨晬婢跺牃鍋撴担绋跨箒閻犲鍟虫竟濠囨晬閸絽顏搁柡瀣矎閹?闂?
  闂?缂?婵?闁活厼鍟块埅鐑芥晬婢跺牃鍋撴担鍝ユ憻濞达絾鎸诲Λ宀勫Υ娴ｇ寮块悘鐐╁亾閻庢稒顨呰ぐ鍧楁晬閸垺褰涢柛?闁哄秴娲ら崳?濠?闁绘鎳撻妵鍥晬瀹€鍕ㄥ亾濮樺磭绠栭悗?  Text/TextField/Dropdown 闁汇劌瀚禍銈夋煂韫囨梻鈧垶鏌呴悩鏍稿绋夋担鍝ユ澖闁绘粌搴滅槐姘跺Υ娓氣偓濞间即寮堕崹顔肩箒閹艰揪璁ｇ槐?  闁搞儳鍋為弫鍦博濞嗗繒纾婚柛蹇曨劜缁辩泧I 閻犱礁澧介悿鍡涘礂閵夈儱缍撻柨娑欑⊕閺嗙喖骞戦鐐獥鐟滅増娲滃ú鎸庢綇閹惧懐骞㈤柛蹇撳帠缁剚绋夋惔銊︻吅缂佸娴囬鈺呭及鎼存稈鍋撻崒姘伎闂?  闁稿绻愰妶鑺ョ┍濠靛棛鎽犻柛锔哄妽濠€浼村捶?user_data.json闁?- **闁搞儳鍋為弫鍦博?*闁挎稒宀搁弫濠冿紣?/ 闁告娲濋惁?/ 閻庣數鍘ч崣鍡欐嫚閺囩偛绁?/ 閻庢冻缂氱弧鍕箮閵夈儲鍟為柣銊ュ閸ㄥ綊姊介妶鍡樻毉濞戞挸鎼崹闈涱潰閵夈儱鐏╅梻?闁炽儲鏌￠埀?  闁哄绱曞ú鐗堟交濞戞ê寮?`recycle_bin.json`闁挎稑鐗愰惁顖炲础闁垮鐎ù鐘烘硾鐢偊宕锋０浣虹闁伙絾鐟ょ划搴㈢鎼粹€崇仚閻炴稏鍔戝▓锝夋寠韫囥儳骞㈤柟韬插劚閹诧繝寮崶锔筋偨
  缂佸顕ч崣?`recycle_notes/`闁挎稑顧€缁辨繄鎷嬮崜褏鏋傚銈夋涧瑜版煡鏌呴幇顓熻拫闁诡厹鍨归ˇ鏌ュΥ娴ｉ晲姘﹂幖瀛樻礀閸ㄥ綊姊介妶鍡楃仐濞戞挴鍋撻梺娆惧枟缁旇崵绮氶悮瀵稿耿
  鐟滄媽顕х花鎶藉礆閻樼粯鐝熼柡鍐煐婢х娀鎮ч埡鍐╁€為柛鎺斿█濞呭酣寮崶锔筋偨闁靛棗鍊介鏇犵磾椤旀槒鍘柛蹇斿▕濡挳宕堕悙瀛樻毆缂佹梹鐟ュ畵鍡涘炊閻愭彃鐓?v1.2.x 闁烩晛鐡ㄧ敮鎾礆閻樼粯鐝?  閻炴稑濂旂拹鐔煎Υ?- **PDF 閻庣數鍘ч崵顓㈡晬閸儲绁╅柤杈ㄦ⒒缂嶅鏁?*闁挎稒宀搁弫濠冿紣濡粯鎷遍柨娑樼墕閹牊锛愬Ο鍏肩獥/闂侇偄顦甸妴?缂佹稒姊归、宥団偓闈涙贡閸?閻熸瑱绲鹃悗浠嬫晬婢跺牃鍋撴担绋跨閻犲洤绉靛﹢?  闁挎稑鐗愰惁婵嬪级閳ュ啿骞㈤柨娑橆槶閳ь兛绀侀鐔哥▕閻樺啿袚闁告稑顭槐姗玜rkdown 閺夌儐鍓氱敮鎾绘晬濮橆厾鍨煎Λ?閻炴稏鍔嶉悧?闁告帗顨夐妴?鐎殿喗娲滈弫銈夋晬婢跺鐟忕紒顐ょ帛濠€浼村捶?  閻庣數鍘ч崵顓㈡晬濞変躬portlab + Windows 缂侇垵宕电划鐑樼▔椤撶喐鐎悗娑欍仦缂嶅宕橀崨顓犮偟闁挎稑鐭佺欢顓㈠礄閸濆嫬鐓?`exports/` 妤犵偞鍎奸崵婊堝礉?  闁瑰灚鎸哥槐鎴﹀Υ?- **閻庝絻澹堥崺鍛村触閸繆瀚?*闁挎稒鑹鹃崺娑欙紣?+ 闁告娲濋惁?+ 闂佹寧鐟╅。?闁?闁靛棗鑻鐔哥▕閻橆喒鍋撳蹇曠iOS 闁告帒妫欓宀勫箳瑜屽▎銏ゅ礆閸ャ劌搴婇柨娑樺缁椾胶鎹勯婊勬殸
  闁绘挆鍐煑闁烩晝顥愰幓顏堟晬婢舵稓骞㈤柟韬插劚閹?+ 闁瑰瓨鍔楅崫?闁?闁靛棗鏈慨銈夊川婵炲簱鍋撳蹇曞耿闁绘瑯鍓涢悵?AI 闁稿繈鍎辫ぐ娑㈢嵁鐠哄搫寮抽柕鍡楃焷椤旀洜绱旈琛″亾瀹ュ啠鍋撻崒鐐偓濠囧冀?  濞?8 濡炪倛顫夐弫褰掑极濞戞绀?5 濡炪倕绠嶉埀顒€鍊瑰Λ顐ゆ崉椤栨粍鏆犻柛蹇嬪姂閸庡瓨绌卞┑鍫熸畬闁稿繒鍘ч鎰版晬閸儺娴曞銈夋涧閹烩晠骞戝畡鏉垮耿闁靛棔绀侀ˇ濠氭焾閵娿劎鍎查弶鐑嗗厸缁楀宕ｅΔ鈧總鏍传瀹ュ繒绀嗛柕?
### Compatibility

- 闁圭鍋撻柡鍫濐槹濡偊宕濋悢璇插幋闁挎稑鐗婅啯闁?闁告帞鍏橀。?缂侇喗鍎抽幆?閻庣數鍘ч崣鍡楊浖?閻犲洤瀚崹搴☆浖?闁硅翰鍎遍幉鈥愁浖?闂佹寧鐟╅。浠嬫煂瀹ュ懍绮?AI 闁告帗甯熼惁婵嬫晬婢跺寒鏀藉☉?  濞ｅ洦绻冪€垫梹绋夊鍛秮闁挎稒鐭杙aper_questions`闁靛棔璁ore API 濞戞挸瀛╁Λ锕傚嫉婢跺娈堕柟璇″枟閻楃顕ｈ箛鎾舵殮闁稿繈鍔岄崥瀣偓鐟扮畭閳?
## [1.2.6] - 2026-12-08

### Changed 闁?闁告凹鍓欐慨蹇曟嫚閸℃鐒肩憸鎷岊嚙缁ㄦ娊宕㈤弰蹇庣矒缂傚啯鍩婄槐娆撳船椤栨瑧顏遍柛鎰噽閻ゅ棗螣閳ュ磭鈧兘鏁嶇仦鍙ュ垝濠?鐎殿喒鍋撶紒鐘插船瀹撳棝鎮?闁?
- **闁告帞濞€濞呭酣宕楅妸鈺佸姤婵☆垪鈧磭鈧攱绋夌€ｎ厽绁板ù鐙呯悼閻?*闁挎稒鐡猯istening_media.py` 濞戞挸绉撮崯鈧柛鏍ф噹閹牊绂掔拋宕囩Э缂傚啯鍨圭划鍓佹崉椤栨氨绐?  闁挎稑婢唕llib 濞戞挸顑堝ù?闂佹彃绉烽惁?hf-mirror 缂佹棏鍨抽崑锝夊极缂堢姷绉肩紒澶婎煼濞呭酣鏁嶅畝鈧€?75 閻炴稑鐭夌槐姘跺Υ閸屾繄妲曢柛鎺濆亝鑶╅柛銊ヮ儏瑜把囧嫉?  faster-whisper-base.en 濞戞挴鍋撳☉鎿冧悍缁辨繈姊捐箛鎾舵殧閻熶礁鎳庣€垫﹢宕橀崨顖滄瀭闁挎稑婀痚tup 閻熶礁鎳庨崣?`{app}\models\`闁?  dist 闁稿繐绉撮悾銊ф啑閸涱垰顣奸柛姘灱濞叉媽銇愰弴鈥虫閻?`models\`闁挎稑顧€缁辫京鎲撮敐鍡欌偓鑺ャ亜閸濆嫮纰?= 闁哄牜鍓氬┃鈧紓鍌涙尭閻?闁?闁告劕鎳愰悿鍡涘礈椤栨稒鎷遍柨?  濞戞挶鍊涢埀顒€鎳愬▓鏇犵磽閾忚绾柟鎭掑劜婵倝鏌ㄥ▎鎰倒缂佲偓濞差亜娅㈤悷浣告噳閳ь剚鏌￠埀?*濞寸姾顔婄紞宥夊箚閸涱厼鏋屽☉鎾愁儔閸忔ɑ绋夊鍛闁煎疇妫勮ぐ鍌滄導闁垮鐏楃€殿喚鎳撻崵顓熺▔鐎ｎ厽绁?*闁?- **缂佸顭峰▍?small.en 闁告瑯鍨堕埀顒€顦拌啯闁?*闁挎稒鑹惧濠氬矗閼奸鍟庣紓鍐惧櫍閸ｅ嘲鈻撶€ｎ剚娈岄柣?small.en 闁煎浜滄慨鈺呭炊閻愯　鍋撻埀顒佺▔?  base.en闁挎稒绋掕啯闁搞劌顑勭粭鍛村箯婢跺鐭岄柛?base.en闁挎稑鐗嗛崬瀵哥磾椤曞棛绀嗛柕鍡楀€堕埀顒€鑻槐鎴炴叏鐎ｎ亜鐎婚柡瀣姂閳ь剙绉崇粭澶愬礃瀹ュ懎姣夐柣婊堫暒缁楀懏娼悾灞糕偓妯兼媼閵堝棭鏀遍柕?- **闁稿繒鍘ч鎰板籍瑜忕槐锔锯偓娑櫳戦悥锝囨媼?*闁挎稒纰嶅Λ顓㈠嫉閻旂⒈鏆曠紓鍐惧枤缁憋妇鈧稒锚閸熸捇宕楅妷褎鐣?`{"model_bin": ...}` 闁哄秴娲╅鍥煂瀹ュ棙鐓€
  閻熸瑥妫旂拹鐔煎嫉婢跺娅忛柕鍡楀€归婵嬪礈瀹ュ棙鐓€闁哄秶鍘х槐锟犲冀閿熺姷宕ｉ柟璺猴龚缁绘牜鐚鹃懡銈囧閻庢稒顭堥銈夊礆閵堝嫯绀?濞戞挸绉撮悺銊╁捶?闁挎稑鑻畵鍡樻媴閹稿範渚€宕圭€ｎ亞鏆氬┑鍌涘灊缁″啯瀵煎顒冨墾
  闁?闂傚洠鍋撻悷鏇氱閸樻稒绋夌€ｎ厽绁伴悹鍥ф閸╁棗螣閳ュ磭鈧?缁绢収鍠涢璇差浖閸″繆鍋撻弬琛″亾閺冨洨绠规慨婵撶稻濡?闁哄嫬瀛╁Σ鎴﹀礃閸涱垳鏋傚ù婊冩缁绘洜鎲版担鍦勾濞戞挸顑堝ù?闁汇劌瀚悧鎾炊閻欏懐绀?  闁哄牜鍓涙晶妤呭触鐏炵偓顦уǎ鍥跺枛椤﹀弶绂嶉崱姘辩闁哄銈囩唴鐎垫澘瀚ㄩ埀?- 闁告帒娲ら崹?閺夌儐鍓欓崯?缂侇喗鍎抽幆澶屾媼椤撶姷鐭婃繛缈犺兌閳诲吋绋夋惔銏★紗闁哄牆顦悿鍕偝閺夎法鏆氶柛蹇嬪妺缁旀挳鎳涙潏鍓х濞寸姴鎳忚啯闁搞劌顑堥獮蹇涘矗閺嶃劍鐓欑€殿喖绻戦弫鍏肩▔閾忕懓鍤遍柡鍫墮濠€鎾Υ?
## [1.2.5] - 2026-12-07

### Changed

- **ASR model bundled with the installer (restore "works out of the box")**:
  the listening drill previously required a one-time model download
  (default `small.en`, ~461 MB from hf-mirror) before the first analysis;
  on machines where the download kept failing the drill was unusable.
  - The Setup installer now ships `faster-whisper-base.en` (139 MB) into
    `{app}\models\faster-whisper-base.en\`; the model resolution order is
    app-data cache 闁?bundled copy 闁?(legacy) download fallback, so a fresh
    install transcribes immediately with zero network access.
  - `DEFAULT_MODEL` switched from `small.en` to `base.en`; the model picker
    keeps `small.en` as an explicit opt-in (download dialog only appears for
    non-bundled models).
  - `listening_media.py` gains `bundled_model_dir()` / `bundled_files_ok()` /
    `model_available()`; `analyze_audio` reports whether the bundled copy was
    used; UI wording updated ("鐎瑰憡褰冨銊х磼椤忓海绀勯柛鎰噽閻ゅ棝鏁?).

## [1.2.4] - 2026-12-07

### Changed

- **Event-driven bridge wake-up (replaces scheduled-task polling)**: the previous
  design relied on a TeleAgent cron job scanning `ai_bridge/pending` every 5
  minutes 闁?slow (up to 5 min latency), always-on, and out of the user's
  control. Bridges are now event-driven at the moment a task is written:
  - New `wake_teleagent()` in `cetapp/skill_bridge.py`: copies the trigger
    phrase for that bridge kind into the clipboard (pure-ctypes
    `CF_UNICODETEXT`, zero dependencies) and brings TeleAgent to the front via
    the official deep link `teleai-cowork://open` (falls back to the existing
    exe launch when the protocol is unavailable).
  - All four task-creation sites now wake TeleAgent automatically: import
    fallback (parse), submit without AI / AI failure (score), paper analysis
    and wrong-question summary (note).
  - Users switch to the TeleAgent window and press Ctrl+V + Enter (the phrase
    is already copied) 闁?or just say it 闁?and the single-run processing starts
    immediately; no 5-minute wait, nothing running in the background.
  - Import/notes score dialogs updated to the new wording; the trigger phrase
    is also embedded in the bridge task payload (`trigger` field).
  - Result side is unchanged: the existing 30s done-watchers keep merging
    scores/papers/notes automatically once TeleAgent writes them back.

## [1.2.3] - 2026-12-07

### Changed

- **Fully automatic bridge ("zero manual steps")**: every TeleAgent bridge
  flow is now automatic end to end 闁?no trigger phrases, no manual merges.
  - **Score bridge**: after a paper submit that falls back to the bridge,
    the app polls the done directory every 30s; once TeleAgent writes the
    scores back they are merged into the record automatically and the
    result page refreshes in place (or a toast points to "闁告ê妫楄ぐ鍫曞箣閹邦喖鎽? if the
    user navigated away). The "闁告艾鐗嗛懟?TeleAgent 閻犲洤瀚崹? button remains as a
    manual fallback.
  - **Import bridge**: the fallback dialog now reads "鐎规瓕灏ù鍡樼?TeleAgent
    闁挎稑鐗愰崵婊堝礉閵娿儺妲遍柣鐐叉閼垫垿鏁?, polls done every 30s, auto-merges the parsed paper
    into the library, closes itself and jumps to the exam page.
  - **Note bridge (閻犲洦娲栧畵搴ｆ喆閿濆棛鈧?/ 闂佹寧鐟╅。鍊熴亹閹烘梹鎹?**: prompts now say tasks are queued
    and generated automatically; the reports page already reads new
    reports live on open.
- All bridge copy updated to automatic semantics (no more "闁?TeleAgent
  濞戞搩鍙€椤曗晠鍨?).

## [1.2.2] - 2026-12-07

### Fixed

- **Import hang on scanned PDFs**: the legacy re-parse path could spin for a
  very long time on garbled text extracted from scanned papers (progress stuck
  around 45% with no way out). When the rules engine fails and no AI gateway
  is configured, the import now raises immediately and hands over to the
  TeleAgent bridge instead of re-parsing the same text a second time.
- **Bounded work**: the rules-engine call (extract + structural parse) now
  runs in a worker thread with a 90s bound, and the legacy parser with a 60s
  bound 闁?the dialog can never hang forever.

### Added

- **TeleAgent client integration ("exe knows where the agent is")**:
  `find_teleagent()` / `launch_teleagent()` in `cetapp/skill_bridge.py`
  detect the TeleAgent desktop client (user override via
  `<data_dir>/agent_path.json` 闁?common install roots 闁?registry uninstall
  entries). After a failed import falls back to the bridge, a dialog with an
  "闁瑰灚鎸哥槐?TeleAgent" button opens or focuses the client, with step-by-step
  instructions ("濠㈣泛瀚幃濠囧炊濞戞ê褰嬬紒鐙欏喚鍤ら柛蹇嬪劙閹广垽宕?). No polling, no background service 闁?  purely user-triggered.

## [1.2.1] - 2026-12-07

### Fixed

- **Import bridge crash**: `ImportPaperView` referenced a non-existent
  `self.store` attribute while writing the TeleAgent parse task after a failed
  import, so the fallback path itself raised
  `'ImportPaperView' object has no attribute 'store'` and the user only saw
  "婵℃ぜ鍎茬敮瀛樼鐠囨彃顫ら柛鎺撶☉缂傛挻寰勬潏顐バ?. The view now exposes `store` like every other view
  (regression tests in `tests/test_import_bridge.py`).
- **Import fallback scope**: any failed import (with or without a configured
  AI gateway) now falls back to the TeleAgent parse bridge, so scanned or
  exotic PDFs always have a recovery path instead of a dead end.
- **Scoring fallback**: when the in-app AI is configured but a writing or
  translation scoring call fails, the exam view now writes a TeleAgent score
  task so subjective scores can still be merged later (previously only the
  "AI not configured" path did).
- **BOM robustness**: all bridge/paper/config JSON reads switched to
  `utf-8-sig` on both sides (CET-Lab `cetapp` and the skill's bridge scripts),
  so files saved by Windows editors/tools with a UTF-8 BOM no longer fail or
  get silently skipped.

## [1.2.0] - 2026-12-07

### Added

- **TeleAgent import bridge** (`ai_bridge/pending|done`, kind=parse): when the
  rules engine cannot parse a paper and no AI gateway is configured (scanned or
  non-standard PDFs), the import dialog writes a bridge task with the PDF/audio
  paths; the `sjzu-cet-express` skill parses it (rules engine, or TeleAgent
  reads the PDF page by page for scans) and writes back a
  `cet-glass-paper/v1` paper; papers auto-merge into the library on app start
  or when re-entering the import page. Paper import is now fully usable
  without any API key.
- `list_pending_tasks(kind=...)` and `write_parse_task` /
  `merge_done_papers` / `merge_pending_done` in `cetapp/skill_bridge.py`;
  startup merge now handles both scoring and parsed papers.
- Unit tests for the parse bridge (task round-trip, library merge, bad
  payload archiving).
- **TeleAgent report bridge (闁硅翰鍎遍幉鈩冪▔椤撶偟濡?** (`cetapp/notes.py`, `views/notes.py`):
  a new "闁硅翰鍎遍幉? page renders Markdown study reports written by the
  `sjzu-cet-express` skill into `notes/<id>.json` (`cet-teleagent-note/v1`).
  The wrongbook gains a "闂佹寧鐟╅。鍊熴亹閹烘梹鎹? button and each paper card a "閻熸瑱绲鹃悗? button;
  both write self-contained `ai_bridge/pending/` note tasks (kind=note,
  note_type=analysis|error) that TeleAgent turns into reports via the skill's
  new `bridge_note.py` (local word-frequency / long-sentence / wrong-item
  draft stats, then curated Markdown), readable in-app via the report center
  with live refresh 闁?no merge, no restart, no network. `write_note_task` /
  `pending_note_tasks` added to `cetapp/skill_bridge.py`; unit tests included.

## [1.1.0] - 2026-12-06

### Added

- **Rules-engine import pipeline** (`cetapp/rules_engine.py`, ported from the
  `sjzu-cet-express` skill engine): three-tier PDF text extraction
  (pdftotext `-layout` 闁?PyMuPDF optional 闁?pypdf), structural parsing with
  precise gaps (question number + line number, never guessed), KEYS grid
  sampling verification, passage splitting, and a converter into
  `cet-glass-paper/v1`. Import now prefers this local, zero-AI, seconds-fast
  path; the previous pypdf+AI pipeline remains as automatic fallback when gaps
  are non-empty (behavior preserved).
- **TeleAgent data bridge** (`cetapp/skill_bridge.py`): when AI is not
  configured, submitting an exam writes a pending writing/translation scoring
  task to `ai_bridge/pending/`. The `sjzu-cet-express` skill (TeleAgent) scores
  it against the CET 15-point rubric and writes `ai_bridge/done/`; scores are
  merged back into history on app startup or via the "闁告艾鐗嗛懟?TeleAgent 閻犲洤瀚崹?
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 闁哄牜鍓欏﹢瀵告喆閸曨偄鐏熺€殿喗娲橀幖鍝ユ喆閿濆棛鈧?from AI 閻熸瑱绲鹃悗?閻熸瑥妫滈～搴ｆ嫚閸℃鐒?
- Import metadata records the used engine (`rules` / `legacy`) and any gaps.

## [1.0.0] - 2026-11-01

### Added

- Liquid-glass Flet UI with responsive desktop/mobile navigation.
- Full mock exam flow: writing, listening audio, split-pane reading, translation.
- Absolute deadline countdown, autosave/resume, auto-submit, and history.
- AI selection translation with a persistent wordbook.
- AI writing/translation scoring (CET 15-point scale 闁?106.5).
- PDF + answer PDF + audio import with local parsing and optional AI vision OCR.
- Fixed `cet-glass-paper/v1` template and import documentation.
- 45 self-authored practice questions, wrongbook, wordbook, history charts.
- Windows DWM titlebar fix for visible caption buttons.
- Support for papers without a listening section.
- Unit tests for scoring, persistence, timer, paper schema, AI fallback, and wordbook.

### Changed

- Reading banks moved to the top of the right question pane.
- Section B hints show a complete first sentence (full paragraph on hover).
- Reading passages are reflowed into paragraphs with first-line indentation.
- Word bank uses readable cards instead of a single small text block.

### Security / distribution

- No API key is included in the repository.
- Official CET PDFs, answer PDFs, and listening audio are intentionally excluded.
- Runtime data, imported papers, build artifacts, and local screenshots are gitignored.

> AI闁汇垻鍠愰崹?