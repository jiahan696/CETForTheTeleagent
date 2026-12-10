# Changelog

All notable changes to this project are documented here.

## [1.4.8] - 2026-12-10

### 精听
- **暂停/停止真正生效**：停止时先停 fallback、再停 flet 播放器，最后移除 Audio 服务，
  不会出现「进度条停了但声音还在放」。
- **一条播完就停**，不再自动接着放下一段对话；状态显示「本条播放完毕」。
- **进度条可拖动**：换成 Slider，拖动时显示目标时间，松手后跳到该位置继续播放。
- **新增「题目选项」开关**：打开后按音频里读出的题号（如 Questions 1 to 4）匹配试卷题目，
  显示题干与 A/B/C/D 选项。

### 模考
- **不再自动播放听力**：进入听力后显示「开始播放听力」按钮，点击后才开始，给考生准备时间。

### 其它
- `pyproject.toml` 补齐项目元数据（此前为空文件）。
## [1.4.7] - 2026-12-10

### Fixed 鈥?铏氭嫙鏈?/ 鏃?Media Foundation 鐜鏃犳硶鎾斁
- 鎶ラ敊 `MediaEngine error ... 婵€娲诲垱寤?mediasink 澶辫触` 鏃讹紝鏂板**鍏煎妯″紡鎾斁**锛?  鐢?PyAV 瑙ｇ爜鎴?PCM WAV锛岄€氳繃 winmm锛坄winsound`锛夋挱鏀撅紝瀹屽叏涓嶄緷璧?Media Foundation銆?- 绮惧惉涓庢ā鑰冮兘浼氬湪棣栭€夋挱鏀惧櫒澶辫触鍚庤嚜鍔ㄥ垏鍒板吋瀹规ā寮忥紱杩涘害/寰幆鐢变簨浠跺惊鐜嚎绋嬭疆璇㈤┍鍔紝
  涓嶄細鍑虹幇銆屼竴鐩?00:00銆嶇殑鍗℃銆?- 鍏煎妯″紡涓嬫彁绀恒€屾挱鏀句腑 路 鍏煎妯″紡銆嶏紝浠嶅彲璋冮€熴€佸惊鐜€佽烦娈碉紙鐢辫В鐮佸弬鏁板疄鐜帮級銆?- 鑻ョ郴缁熺‘瀹炴病鏈変换浣曢煶棰戣緭鍑鸿澶囷紝浼氭彁绀烘鏌ヨ櫄鎷熸満澹板崱璁剧疆銆?## [1.4.6] - 2026-12-10

### Fixed 閳?鐎瑰顥婇崥搴㈠絹缁€鎭掆偓宀冪槕閸掝偅膩閸ㄥ鏋冩禒鍓佸繁婢朵究鈧?- 鐎瑰顥婇崠鍜冪礄Inno Setup閿涘骞囬崷銊ょ窗閹?`models\faster-whisper-base.en` 娑撯偓楠炶泛鐣ㄧ憗鍛煂缁嬪绨惄顔肩秿閿?  `bundled_model_dir()` 閼宠姤瀵?`exe 閸氬瞼楠?models/` 閹垫儳鍩屽Ο鈥崇€烽敍娑㈠櫢鐟佸懎宓嗛崣顖涗划婢跺稄绱濋弮鐘绘付閼辨梻缍夐妴?- `installer/make-installer.ps1` 婢х偛濮為崜宥囩枂濡偓閺屻儻绱癭dist\models` 缂傚搫銇戦弮鍓佹纯閹恒儱銇戠拹銉礉闁灝鍘ら崘宥勯獓閸?  閵嗗奔绗夐崥顐Ｄ侀崹瀣ㄢ偓宥囨畱鐎瑰顥婇崠鍛偓?## [1.4.5] - 2026-12-10

### Fixed 闁?缂侇喗鍎抽幆澶愬箻椤撶喐鏉归柕鍡楁湰閻楃顕ｈ箛娑欐櫓閻犲浂鍨埀? 闁告せ鈧尙绉跺☉鎾崇У閹?- 闁哄倹婢橀·鍐磼閻斿墎顏遍柟缁㈠幗閺備胶浠?`cetapp/audio_playback.py`闁挎稒鑹鹃崢娑㈡偨?PyAV 閻犲洩宕靛﹢锛勨偓鍦仜椤旀劙宕?缂傚倹鐗滈悥婊堟晬鐏炶棄鏅欏ù婧垮€楃划浼村箻椤撶喐鏉归柛锝庣厜缁?  闁圭虎鍘介弬浣圭▔瀹ュ懎鏅欓梻鍐嚙椤絿绮垫径濠勭 `Audio.play()` 閺夆晜鏌ㄥú鏍晬閸綆鍤夐悹瀣暟閺併倝宕烽妸鈺佸姤闁告帒妫涢獮鍡樻櫠閸愌呯憮婵﹢鏅茬粭澶嬫交閺傛寧绀€闁挎稑顧€缁辨繈寮ㄩ柅娑滅闁活潿鍔嶉幐閬嶅绩閹勭彜
  闁?state/position 濞存粌顑勫▎銏㈡兜椤旀鍚囩€瑰憡褰冪槐鎴炴叏鐎ｎ偅灏￠柡鈧幘鍛鐟滄媽顕х花鍐测槈閸儲鐝熼柕鍡楃灱閸嬶絾绋夐埀顒佺▔鐎ｎ亝鐨戦柛妞烩偓鑼Ф/閻犲浂鍨辨慨銈夊冀閻撳海纭€闂佹寧鐟ㄩ銈夊Υ瀹ュ啠鍋?- 闁圭虎鍘介弬浣瑰緞鏉堫偉袝闁煎浜滄慨鈺傛姜椤掑倻鍨抽柛蹇旂矊缁ㄦ娊鏁嶅杈ㄦ殢 PyAV 閻熸瑱绲块悥婊堝箣?PCM WAV闁挎稑鐗忕槐锔锯偓娑櫭肩花顒勫极閻楀牆绁﹂柣鈺婂枛缂嶅秹鏁嶆径濠冨€甸梺鎻掔Х閻︻垱绋夐埀顒€鈻庨埥鍛WAV 闁?  婵℃鐭傚浼村箻椤撶喐鏉归柛锝冨妼缁烩偓闁绘帟鍩栭弫顕€骞愭担鐑樼暠闁哄秶鍘х槐锟犳晬濞戞ǜ浜奸悹鎰╁劜濡炲倻绱掑▎蹇撴瘔闁告瑯鍨遍幖閿嬫媴濠婂懏鐣卞☉鎿冨幗閺嬪啴骞撻幇顔轰粵闁挎稑鐗嗛幆鍫ユ儑閻旈鏉界紓鍌涚墱閻栨粓濡存笟鈧崳浼村冀妞嬪骸鑺抽柕鍡曠劍濡炲倿姊归崠锛勭闁?- 缂侇喗鍎抽幆澶嬨亜閸偅鐓€濠⒀呭亼閳ь剙鐭傞悡鑸碉紣閹达絿妲氶柡鍌ゅ幑閳ь剙绋勭槐婵囧緞鏉堫偉袝闁哄啳娉涜ぐ鏌ユ儎鐎涙ê澶嶉柣顏勵儏閸╁矂寮崶锔筋偨閻犱警鍨扮欢鐐哄Υ娴ｅ壊鍟囬柛?缂傚倹鐗滈悥婊堝Υ娓氣偓閸ｄ即寮芥搴¤姵闁靛棔鐒﹀鍌炴⒐鐟併倐鍋?- 濞ｅ浂鍠栭ˇ?`_ensure_audio`/`_play_async` 闁哄唲鍐澖闁绘粈鍗抽崳鐑芥儍閸曨剚灏￠柡鈧幆褎鐝ゅ璺虹Ф閺併倖绋夋惔锝呅﹂柟顑胯兌閻濈敻骞€娓氣偓濡埖锛愬Ο绯曞亾?- 闁诡厹鍨归ˇ?`--self-check` 闁稿繈鍎辫ぐ娑㈡晬鐏炴儳鈪甸柛鏍ф噸妤犲洭鎮ч埡浣歌闁?CI 濞戞搩鍙€閸ゆ粌螞閳ь剟宕楅妸鈺佸姤閺夆晜鍔橀、鎴﹀籍閺堢數璐╅悹褎鐗撻埀?
## [1.4.1] - 2026-12-08

### Changed 闂?闂佸憡鍔曢幊鎰版偪閸℃瑦瀚氱€广儱鎳愬銊╂煙绾版ɑ娅呴柛妯荤墵閹虫盯宕橀懠顒佹闂佽桨鐒﹀娆撳Φ閸モ晝妫柤濂割杺濞兼劖淇?
- **缂備礁鍊藉畷鐢稿吹鎼达絾瀚氱€广儱鎳愬銊╂煕閵夛妇銆掑Δ?1842 闂?4031 闁荤姴娲ょ粙鍕濠靛绀傛い鎾跺█閻?1350 闂?2605 闁?*闂佹寧绋戦悧鍡涘箖鎼达絾濯奸柨娑樺椤?6.6k 闁荤姴娲ょ粔闈涱焽椤栫偞鏅鑸电〒缁?  - 闂佽桨鑳舵晶妤€鐣垫担绯曟敠闁规澘澧庣粣姊塃CDICT](https://github.com/skywind3000/ECDICT)闂佹寧绋戝﹢顤廡闂佹寧绋戦ˇ顕€鎳欓幋鐘虫殰?`cet4`/`cet6`
    婵犮垹鐖㈤崨顖氱墯闂佸搫绉村ú銊╊敆閻戣姤鍎嶉柛鏇ㄥ枤濡层倝鏌℃径鍡橆潐缂佽鲸绻堝畷锝夊冀瑜嶅鎾绘⒒婵犲懏鐝柣?闁荤姴娲ょ粔鐢稿焵?婵炴垶鎼╅崢浠嬪几閸愵喗鐓傚┑鐘辫兌閻ゅ懘鎮楀☉娆樻畷妞ゆ柨鐭傞弫?  - 闁诲孩绋掗敃銏ゅ闯濞差亜鍐€缂佸娉曟俊鍥偣閸パ呅㈢紒銊╀憾閺佸秹宕搁惂绠妘-cet-express 闂佸憡鑹鹃張顒傝姳?1842/1350闂?*闂佸憡顭囬崰鎰版偋鏉堛劎鈹嶆繝闈涚墛濞?*闂佺偨鍎查弻锟犲焵椤掍焦顥嗛柣锔界箞瀵晫娑甸崨顖浶撶紓鍌氬€甸崑鎾绘煏?    婵炴垶鎸搁…鐑姐€傛禒瀣ュ〒姘ｅ亾闁绘繍鍠楅敍?婵炴垶鎼╅崣鍐€?婵炶揪绲介柊锝夈€傞懜纰夌矗闁瑰濞€閻涙挸鈽夐幘鍐差劉婵☆偓绠撳鍨緞鐎ｎ亞鐟╅柟鍏兼綑缁绘劙宕ｈ箛娑欑劸闁靛鍊楅悷婵嬫煕濞嗘劧鍏紒杈ㄧ箞婵℃潙鐣濋崟顓炶拫婵☆偆澧楅崹濂告儊?1500闂侀潧妫楃粔鎾敋闁秴绀勯柧蹇撴贡濞夈垽鏌＄€ｎ偆鐭嗙紒妤€顦靛畷锝咁潨閸垹鑰?  - 闂佸搫鍊瑰姗€路閸愨晛绶炵憸蹇曠礄閹殿喗瀚氱€广儱顦介弳銉х磼閻欐瑥瀚崹濂告煏閸℃瀚伴柕鍥ф川閻ヮ亞浠﹂崒妤€浜剧€广儱绻掔粈澶愭煙閻戞ê绗掔紒顭戝弮瀹曟顭ㄩ崘顏冧孩闂侀潻璐熼崝瀣礊閸℃﹫绱ｉ柟瀛樼矌椤撴椽鏌涘顒€鍤辩紒杈ㄧ懄缁嬪顓奸崱妤冩瘍闂佸憡顨堟繛鈧柣婵愬枟閿涙劙骞嬮悜鍡橀槣闂佹寧绋戦¨鈧紒杈ㄧ箞瀵濡烽妸褎袚婵?    閻庡灚濯芥慨銈夋偉閿濆拋娼伴柨婵嗘噽閸╂鏌￠崟顐⑩挃闁靛洦宀搁弫宥呪槈濡搫缍冪紓浣哄珡閸曨剛鍘愭繝鈷€鍛哗闁伙附绻傞蹇涘箵閹哄秶椹抽柣鐘充航閸斿孩顨ラ崶顒€鍌ㄥ┑鐘宠壘濞呫垽鏌ㄥ☉妯煎缂佹鐭傚畷璺衡槈濮樺墎宕滈梻浣瑰絻缁夋挳藝閺屻儲鍤€闁告侗鍓涢悷婵嬫⒑閹绘帞孝妞わ附褰冭彁閻犲洦褰冮～锝夋煥濞戞﹩妾х紒?  - 闁荤姴娲ょ粔闈涱焽椤栫偛绀冮柛娑卞幖缁犵敻姊洪幓鎺斝ｉ柣妤€瀛╅〃銉ョ暆閸曘劌浜炬慨妯虹－缁犳牠鏌ㄥ☉妯煎闁靛洤娲ㄦ禍姝岀疀閹捐櫕娅㈡繛鎴炴尭缁夌敻寮查柆宥呯疀闁绘洖鍊荤粈鍡涙煥濞戞鐒搁柛锝呯摠缁嬪﹥寰勬繝鍌涙殽闂佹眹鍔岀€氼剟藝鐠恒劍鍋?闁诲孩绋掗〃濠傤焽閻楀牊濮滄い鎴ｆ硶閻ゅ懐鈧懓鎲¤ぐ鍐暜閸ヮ剛宓侀柣鎰掗崑?
## [1.4.0] - 2026-12-08

### Changed 闂?AI 闁荤姴顑呴崯浼村极閵堝鐭楃€光偓閸曘劌浜炬慨妯绘构婢规洟鏌ㄥ☉娆掑妞ゆ洟浜跺畷?闁荤喐鐟辩徊楣冩倵?闂備焦瀵ч悷鈺呫€?闁荤姴娲ょ€氼剟宕规惔鈽嗗殨鐟滅増宸婚崑鎾村緞鐎ｎ亶浠村┑鈩冾殔濡妲愬鐮甽eAgent vs 婵犮垼鍩栭悧鐘诲磿?AI闂?
- **闂備緡鍋呭畝鍛婄妤ｅ啯鐒诲璺侯儏椤忋儲淇?*闂佹寧绋戦悧濠囧蓟?`channel.py`闂佹寧绋戦¨鈧紒杈ㄥ閳ь剛鏁搁崢褔宕ｉ崱娆愬珰闁哄洨鍋涚粊褰掓煏閸℃洘绁伴柣锔诲灦瀹曪繝鎮块鍛浮瀵悂骞囬埞鎯т壕濞撴埃鍋撻柡浣革攻閿涙劕螣閾忓湱楔缂備礁澧介崑銊╁焵椤戞寧顦锋慨姗堢畵瀹?  闁荤姴娲ょ€氼剟宕规惔銊︽櫖闁割偅绻傞弲绋棵?缂傚倸鐗婂Σ鎺楁儊瑜旈弫宥嗗緞婵犲啰锛濈紓渚囧亝濡叉帡鎯冮悢鍏煎仺闁靛ě鍛厷婵炴垶鎸撮崑鎾绘煕韫囨挾澧曢柤鏉戯躬婵℃潙鐣濋崟銊ヤ壕濠㈣泛顑呴銉ヮ熆鐠哄搫顏柟顔硷躬瀵剟鎮烽幍顔绢攨闂侀潧妫楃粔顕€鍩€椤掍焦鐓涢柍?  - **TeleAgent 婵犮垼娉涚€氼噣骞冩繝鍥ㄦ櫖闁割偆鍠庨懙褰掓煠閼恒儱濮х紒杈ㄧ箞濮婃崘绠涢弮鈧ˇ褔鏌涘▎妯虹仯闁轰降鍊濋弫?*闂佹寧绋掔喊宥夋焾閵娾晜鍋ㄩ柕濞垮劚閺傃勪繆濡炵厧鍔滈柡宀€鍠庨锝堢疀閵壯咁槱闂佽В鍋?pending 婵炲濮鹃褎鎱?    闂?闂佺厧顨庢禍婊勬叏閳哄懎鑸归柕鍫濐槸閺咁亪鎮楅獮鍨仾闁糕晜绋撶划?闂?闁荤喐鐟辩粻鎴ｃ亹閸屾粍瀚氭い鎾卞焺閺嗘洖鈹戞径妯轰簻濠㈠厜鍋撻柣鐘冲姇閻°劌顭垮鈧弫宥囦沪閻ｅ瞼鈹涢柣搴濈祷閸嬫劙鎯屽Ο鍏煎闁哄鍨电徊娲⒑椤愶紕绛忕紒杈ㄥ哺閺佸秴鐣濋崘鐐杸婵炴垶鎹佸銊х箔婢舵劕鐭楁慨妤€鐗忛獮?  - **婵犮垼鍩栭悧鐘诲磿閹绢喗鐓€鐎广儱娲ㄩ弸?AI 婵犮垼娉涚€氼噣骞?*闂佹寧绋掗悺鐪 闂佸憡鍔曢幊鎰版偪?AI 闂備胶鍋撳畷姗€鎯屾ィ鍐╂櫖?*AI 闂佸搫鐗滄禍顏堝储閵堝洨纾炬い鏃囧Г椤ρ囨⒑椤愩埄妯€闁靛棗绉剁槐鏃堫敊閸欍儳绀?*
    闂佹寧绋戦悧蹇斿閸℃稑鍙?+闂侀潧妫楅張顒€锕㈤銏＄厐鐎广儱娲ㄩ弸鍌炴煏閸℃孝缂佹劖锕㈠?+闂侀潧妫楅懟顖炵嵁閹剧粯鐓€鐎广儱娲ㄩ弸?AI闂侀潧妫楃粔鐢碘偓鍨矒閺岋箓顢氶崱娆戭槴闂?- **闁诲海鏁搁崢褔宕ｉ崱娑欑叄闁硅鍔楅悢鍛存煛閳ь剝銇愰幒鍡椾壕?*闂佹寧绋戝濉縤ews/import_paper.py` + `pdf_import.py`闂佹寧绋戦¨鈧紒?  - 闂佸憡甯炴繛鈧繛?闂佸搫鐗滈崜娆忥耿鐎靛憡鍠嗛柛鏇ㄥ亜閻忕喓鈧鍠楀ú姗€骞栭崨濠傤嚤婵☆垰鎼敮?闂佹眹鍔岀€氭壆鍒掗婊勫闁靛牆鎷嬮崵銈夋煕韫囧鍔ラ柣顓熷劤椤曘儵宕熼崜浣侯槱`build_imported_paper` 闂佸搫鍊瑰姗€路?    `use_rules` 闂佸憡鐟ラ崐褰掑汲閻斿吋鏅悘鐐电摂閸ゃ倝鏌涜箛瀣姦闁靛棗顦靛畷鍫曞传閸曨厽姣庢繛?`False`闂佹寧绋掔粙鎺曞暞闂佺鍕╀沪缂佹鐭傚畷锟犲即閻旀亽鍋炴繛锝呮处缁诲嫰寮抽埀顒€銆?CLI 闂佺厧顨庢禍婵嬎夐崨瀛樻櫖濠㈣埖绋撻獮?  - 闂?TeleAgent闂佹寧绋掗悺鐚抜mport_via_teleagent` 缂備焦鏌ㄩ鍛暤閸℃稒濯伴柤鎭掑剸婢跺顩烽悹鍥ㄥ絻椤?闂佸摜鍋戦崐婵嬪疮?濠碘剝銇滈崕杈╂閳哄啠鍋撻悽闈涘付闁兼潙锕︾划?    闂佹寧绋戦悧鍡涘箚?done 闁哄鍎愰崰娑㈩敋濡ゅ懏鍤婃い蹇撳琚熼梺绋跨箞閸庤京鑺遍柆宥嗘櫖濠㈣埖绋撻獮?  - 闂備緡鍋勯ˇ顖炈囨繝姘劸?AI闂佹寧绋掓穱娲憘?pypdf 闂佸湱绮崝鏇°亹?+ 闁荤喐鐟ュΛ婊堬綖?OCR + `parse_cet_text` + AI 缂備焦绋掑褰掋€?
    闁荤喐鐟辩徊楣冩倵?闂佽偐鍘ч崯顖炲几閸愨晜娅犻柣鎰絻缁讳線鏌?*婵犮垺鍎肩划鍓ф喆閿旂晫鈻旂€广儱鎳庨弲娆撴煠婵傚绨诲┑顔规櫊閹峰啴鎳為妷?*闂佹寧绋戦張顒冦亹娴ｈ櫣鐭嗛柣鎴炆戦弳顓㈡⒑?TeleAgent闂?- **婵炲瓨鍤庨崐鏇炵暤鎼达絾瀚氶柛鏇ㄥ亜閻庡鏌￠埀顒冦亹閹哄棗浜?*闂佹寧绋戝濉縤ews/paper_exam.py`闂佹寧绋戦¨鈧紒杈ㄥ濞戠敻顢欏▎鎯ф倠婵炲瓨鍤庨崐鏇炵暤鎼淬垻鈻旈柡鍐ｅ亾婵犫偓娴ｅ湱鈻旈柡鍕禋濞煎骸螞閻楀煫鑲╃礊閺冨倻椹抽柡鍐ｅ亾婵?  閻庢鍠栫紞濠囧焵椤掍礁鍝哄ù婊勫劤椤╁ジ宕遍鐘茶€縏eleAgent=闁荤姴娲ょ€氼剟宕规惔銏㈩浄閻犲洦褰冮～銈夋煢閳ь剟鎳為妷瀣樀閺佸秹宕奸悢鍛婂闁哄鍎愰崰妤€鈻撹箛鏇熷?0 闂佸憡甯掑Λ瀵告濠靛绀冩繛鍡楃箲缁€鈧梺鐓庮殠娴滄粍鎱ㄩ埡鍛Е闁割偅绻嗙€氭瑩鏌ㄥ☉姗嗘缂?  婵犮垼鍩栭悧鐘诲磿?AI=闂佸搫鐗滈崜姘攦閳?15 闂佸憡甯掑Λ妤呭春濡ゅ啯瀚氶柛鏇ㄥ亜閻庡鏌ㄥ☉妯煎鐎规洜鍠愰敍鎰熼幁鎺嶆澀闁荤姵鍔戦崕鎵垝濞戙垺鍤婃い蹇撳琚熼柡澶屽剱閸撴俺妫㈤梺绋跨箲缁瞼鑺遍幎鑺ユ櫖濠㈣埖绋撻獮銏ゆ偤閹烘垶鍣烘俊鐐插€块幊娑㈩敂閸曨倣妤€霉濠у灝鈧洖鐣?  婵烇絽娲︾换鍐偓鍨閹虫盯顢旈崟顐嶆淇婇妞诲亾瀹曞洨顢呴梺鎸庣☉濠€寤?闂佸憡鐟崹鎶藉极閵堝鐒奸柟鍨偓姘舵煥濞戞瀚伴柟顖欑窔瀹曟艾鈻庨幋鐐靛嚱闂佽浜介崕鎾箚閵堝拋娴栭柕澶樺灣缁€鍡涙煥濞戞瑧鈯曟俊顐犲€栫粙澶愬及韫囷絾缍嗘俊顐ゅ鐪夌紒妤€顦锝囨喆閸曞灚鏁遍梺?- **闁荤姴娲﹀ú鏍х暤鎼达絾鍠嗛柨婵嗘閳?闂備焦瀵ч悷鈺呫€傞崐鐔翠汗闁圭儤姊归幑鍫ユ煛閳ь剝銇愰幒鍡椾壕?*闂佹寧绋戝濉竌per_exam.py` + `wrongbook.py` +
  闂?`ai_notes.py`闂佹寧绋戦¨鈧紒鍙樺嵆閺屽懏寰勬繝搴⑩枎闂?AI 闂佸搫鍟晶搴ㄥ极闁秴瀚夋い鎺嶇劍缁?AI 闂佺儵鏅涢悺銊ф暜閹绢喗鍋ㄩ柣鏃傤焾閻?Markdown 闂佺缈伴崕閬嶅箟閿熺姵鏅?  闁诲孩绋掗敋闁?`notes/`闂佹寧绋戦悧鍛箔瀹€鍕闁逞屽墴閹虫鎳為妷瀣槹缁傚秷顦村褍娼″畷銉т沪閸撗€鍋撻鐐存櫖閻忕偞鍎宠闂佸憡绋戦敃顏堝Υ婢舵劕纭€闁惧浚鍋呴ˇ褔鏌涘▎妯虹仴妞ゆ洑鍗抽弫宥団偓鐟扮enerated_by`=
  婵犮垼鍩栭悧鐘诲磿閹绢喗鐓€鐎广儱娲ㄩ弸?AI闂佹寧绋戦ˇ顓㈠焵?
### Changed 闂?闂佸憡甯楃敮鐔兼儊濠靛牏绀勯柡鍕箳濡差垶鏌￠埀顒勬焻濞戞粎顦版慨鎹懎校闁绘牭缍佸浠嬪礋椤斿墽顔呴柣蹇撶箰缁绘帡鎮伴妷鈺傛櫖闁割偅绮庨惌灞筋熆閼哥數澧甸柛?AI闂?
- `app.py`闂佹寧绋掑畝鎼佸焵椤掆偓椤︻噣鎳欓幋锕€妫橀柛銉ｅ妽閹烽亶鏌涘顒傚嚬缂佹顦靛畷妯侯吋閸涙澘澧鹃梺绋跨箞閸斿矂鎯?BottomSheet闂佹寧绋戦張顒勫极閸忚偐鈻?**overlay 濠电偞鎯岄崰鏍儑閹殿喕鐒婇煫鍥ㄦ礈瀹?*闂?  `Win32 GetCursorPos + ScreenToClient + GetDpiForWindow` 闂佸憡鐟﹂悧鐘垫閸洖鍐€闁搞儺鍏橀崑鎾诲及韫囨洖绔奸梺绉嗗嫬濮堥柣?  闁诲氦顫夐惌顔剧礊閸涘瓨鏅柛顐悼閻濆墎绱撻崒娑辩劸闁搞倖绮撳畷婵嬪Ω閵夛絼绮撮梺鍛婄懄閻楊厾妲愬┑瀣棃?Windows/闂佽浜介崹铏圭矈鐎涙ê绶為弶鍫亯琚濋梻渚囧亐閸嬫捇鏌涢妷褍浠ч柣娑栧劦瀹曪綁鏁愰崟顔煎箑闂備緡鍣悡澶屾濮樿埖鏅慨瑙勵儣 闂佸搫鐗滄禍顏堝储閵堝洨纾炬い鏂垮悑闊剟鎮樿箛鎾剁闁?  闂佸憡鍔曢幊鎰垝娴兼潙绀勯柟顓熷坊閸嬫挾浠﹂挊澶岊唽闂備焦婢樼粔鍫曟偪?AI闂侀潧妫楃粔鎾矗閸℃稑鐭楅柨婵嗙箳楠炪垻绱撻崼鐔割潡闁幌佸嫬绶為弶鍫亯琚濋柣蹇撶箰缁绘帡鎮伴妷鈺佺闁告侗鍠栬闂備焦瀵ч悷杈╂?0 缂備礁顦扮敮妤€螞閵堝绠肩€广儱瀚粙濠囨煠婵傚绨诲┑顔规櫊瀹曟骞庨懞銉川闂?  闂佹寧绋戦悧鍡涘礄閿涘嫧鍋撻崷顓炰沪缂?Flet 1.0.5 `page.overlay` + `Container(left/top)` 缂傚倷鐒︾换鍌烆敋椤旈敮鍋撶憴鍕叝缂傚秴鎳橀幃浠嬫偄閸涘﹥鐝￠梺闈涙閸嬪﹦妲?
### Added 闂?闂佸搫琚崕鎾儊濠靛鏅柛顐ｇ箥閸斿懎鈽夐弮鍌氣枅闁靛棗顦辩划顓㈩敆閳ь剙煤閹炬枼鏋旂痪鏉款槺缁€? 闁荤姴娲ょ粔瀵歌姳鏉堚斁鍋撻悽闈涘付闁?
- **闂佸憡鍔曢幊鎰版偪閸℃稑鐐婃繛鎴灻ぐ瀣磼閻欐瑥妫涘Σ銈夊箹?*闂佹寧绋戦悧濠囧蓟?`cetapp/vocab.py` + `assets/vocab/*.csv`闂佹寧绋戦¨鈧紒?  CET4 1842 闁?/ CET6 1350 闁荤姴娲ょ粙鍕濞嗘挸瑙︽い鎰跺閸欓箖鏌?闁荤姴娲ょ粔鐢稿焵?闂備焦褰冮敃锝囩不?闁荤姴娲ょ粔鐢告偋鐎靛憡瀚氱€广儱娲ㄧ壕?婵炴垶鎸搁…鐑姐€?婵☆偆澧楅崹瑙勵殽閸ヮ剚鏅鑸电〒缁€?  闂佺绻堥崝搴ㄢ€栭崶鈺冩／闁告牭绱曢獮顢㏒V 婵?sjzu-cet-express 闂佺懓鐏堥崑鎾绘煠鐎圭姵顥夐柟顔芥尭閳瑰啴骞囬埞鎯т壕?- **闂佸搫琚崕鎾儊濠靛绀嗛柛鈩冿供閸?*闂佹寧绋戦悧濠囧蓟?`views/dictionary.py`闂佹寧绋戦懟顖烆敆閻斿摜鈻曢柣妯荤湽閳ь剙顦靛顒勫级濞嗙偓婢旈梺闈涙閺堫剟鎮￠敍鍕珰鐎广儱鍟犻崑鎾愁吋韫囨洜顦梺?  闂佸憡鎸哥粔鍓佹閹达附鍤傞柡鍐ｅ亾闁稿繐鍊块獮鏍ь煥閸涱厼浜?闂?闁荤姴娲ょ粔闈涱焽椤栫偛纭€闁宠棄鎳愮粈鍕涢悧鍫濈仼濡?缂備胶瀚忛崘銊у姸閻庡灚濯芥慨銈夋偉閿濆违濞撴埃鍋撻柛锝呯摠缁嬪﹥寰勯崼姘壕濞达絿鏅Σ銈夋煛瀹ュ懐鐣柍褜鍏涘鎺斺偓闈涙湰閿涙劕顫滈崼銏㈩槴闂?闂佸憡姊绘慨鎾矗閸℃稑纭€闁哄浄绱曞Σ銈夋煛閸偄澧剧紒?  闂侀潧妫楅悺鎱?婵炴挻鑹鹃鍛般亹閻愬鈻旈幖娣灪閻戯箓鏌ｉ姀銏犳灆闁伙附绻堟俊鏉戭吋韫囨洜顦╅梺?`ai_agent.word_details`闂佹寧绋戞總鏃堟嚈閹达附鍤愰柛娆愵焽娴兼劙鏌?濠电偞褰冩晶浠嬪极閹捐埖瀚氱€广儱妫欓ˉ鎴︽煥濞戞﹩妾х紒?  AI 闂佸搫鐗滄禍顏堝储閵堝洨纾炬い鏃囧Г椤ρ囨煙缁嬫妯€闁圭纾槐鏃堫敊閸欍儳绀傚Δ鐘靛仩濞夋稓妲愰埡鍐ｅ亾娴ｅ啫顥嶆い鏃€娲滅槐鏃堫敊鐞涒€充壕?- **闁荤姴娲ょ粔瀵歌姳鏉堚斁鍋撻悽闈涘付闁?*闂佹寧绋戦悧鍡楃暦閻旂儤瀚氱€广儱妫欓幏鍗烆渻閵堝洤浠柍褜鍓欓惌渚€鎯佸┑鍥ㄥ劅闁圭偓鍓氶崵銈夋煕閹寸偘鑸柍褜鍓欑粔鐤亹瀹ュ纭€闁哄浂浜炵粈鍡涙煥濞戞瑨澹樻い鏇憾瀹曟瑩鎮滃Ο渚殹闂佸搫鐗嗛ˇ顖毭洪幘鍓佹／?闂佺娴氶崢鐐殽閸ヮ剙纭€闁哄浄绱曞Σ?  闂?842/1350闂佹寧绋戦ˇ顓㈠焵椤戣法顦︽繛鍙夋尵閻ヮ亣顦归柣婵愬枟閿涙劙骞嬮敐鍥ㄐ?1500闂侀潧妫旂粈渚€宕ｅ杈╂／鐟滄棃鎮甸鏂ょ矗闁硅揪绲垮Σ?1500闂佹寧绋戦悧鎾绘偟椤旀枻绱ｉ柟瀛樼矌閸犳﹢鏌涜箛鎾跺鐟滄澘娲ㄩ幖?1500闂?  闂佺娴氶崢鐐殽閸ヮ剙绀傞柕濞炬櫅濞?1350闂佹寧绋戦¨鈧紒杈╂穿TF-8-BOM CSV 闂?`<闂佽桨鑳舵晶妤€鐣垫笟鈧幆鍕敊閼测晝协>/exports/`闂佹寧绋戦懟顖烆敋闁秴绀勯柛婵嗗閸婄敻鏌ゆ總澶夌盎濠殿喒鏅犻獮宥夊箻瀹曞洨锛涢梺?
### Fixed

- Flet 1.0.5 闂佺绻掗崢褔顢欓幇鐗堟櫖婵繃鐡峯pupMenuItem` 闂傚倸娲犻崑鎾绘煟?`content=`闂佹寧绋戦悧鍛箔婢舵劕缁╂い鏍ㄧ☉閻?`child`/`text`闂佹寧绋戦ˇ顓㈠焵?
## [1.3.0] - 2026-12-08

### Added 闂?闁荤姳绀佹晶浠嬫偪閸℃瑥瀵查柤濮愬€楅崺?/ 闂佹悶鍎抽崑鐐哄极閸︻厾鍗?/ PDF 闁诲海鏁搁崢褔宕?/ 闂佸吋妲掗～澶愭倶婢跺妲归幖娣妼濞呫垽鎮规担鐟扮妞ゆ挻鎮傞弫宥夊醇濠靛棭娼梺鐓庡帠缁瑥霉閸岀偛绀嗛柣妯挎珪閺嗩參鏌?
- **闁荤姳鐒﹀畷姗€顢橀崫銉ュ闁煎鍊楅崺鐘绘⒑閹绘帞校闁诲寒鍨堕弫宥夊捶閹煎潮le 缂備胶濮崑鎾剁磼閹惧懐鐣垫い銉︽崌閺?*闂佹寧绋掗悺鐚糷eme.py` 闂備焦褰冪粔鎾疮閹惧鈻旈柟顓熷坊閸嬫挾浠﹂悙顑句户婵炲濮伴崐妤佹櫠濠靛违鐎广儱妫涙禒鎼佹煛?闂佺偨鍎查弻锟犲焵?  婵炲濮伴崐妤佹櫠濠靛洦浜ら柟閭﹀灱閺€浠嬫煛閸愵厽纭剧憸鐗堢叀楠炴垿锝為鍓ь槷`apply()` 闂佺娉涢敃銉╁蓟婵犲洦鍤岄柛娆忣槹缁舵煡鏌涘顒佹拱妞ゆ帞鍋ゅ畷妯衡枎韫囨梻顦ラ梺鍦暯閸嬫捇鏌￠崼婵愭Ц闁告埊绻濆畷婵嬫偐閻戞銈伴柣鐔哥懃濡霉濡綍鐔煎灳閾忣偄浠撮梺?  闂佺懓绠嶉崹濂稿磻閸℃稑纭€闁惧浚鍋呴ˇ褔鏌ｉ姀銏犳瀾闁哄懌鍎垫俊瀛樻媴鐟欏嫸楠忛梻鍌氭礌閸嬫捇姊洪幓鎺斝㈤柟顖氶叄婵℃挳宕掑☉姘ュ亾闂?濠电儑缍€缁偓绔熸繝鍥х煑閻忕偠澹堥崢顒勬煙椤戭剙妫楅ˉ蹇涙煛?闁?6 缂傚倷绀佺€氼剙顔忔潏鈺傚闁告劦鍘奸ˉ蹇涙煥?  缂備胶铏庨崹鍨珶婵犲洦顥?+ hairline 闂佸憡甯掑Λ妤佺珶?+ iOS 缂備緡鍨靛畷鐢靛垝濞差亝鍤岄柤纰卞墯閻ｉ亶鏌￠崒娑橆棆缂侇喖绉电粋鎺旀崉娓氼垱鈻庨柣鐔哥懃閸嬪﹦妲愬▎鎾崇濠㈣埖鍔栫亸?闁诲簼绲绘竟鍫ュ春?闂佸憡顨愮槐鏇熸櫠?
  闂佸憡甯掑Λ娆擃敊瀹€鍕鐟滃苯鈻庨姀銈呯闁靛ň鏅涢崝銉╂⒑閹绘帞肖缂侇噮鍨堕弫宥嗗緞濞戞氨顦紓浣瑰姈椤ㄥ懓銇愬☉銏犲唨闁搞儺鍓﹂弳顖炴煛瀹ュ懐绠虹紒鎰剁節濮婃崘绠涢弮鈧～鏍煛閸℃ǜ浠犻柍?- **闁荤姳绀佹晶浠嬫偪閸℃瑥瀵查柤濮愬€楅崺鐘绘煥濞戞澧涢柡灞斤攻閵囧嫰鎮介崨濠冦€冮梺?*闂佹寧绋掗懝楣兯囬懡銈嗗枂闁稿本涓规担鍓插殨闊洢鍎崇粈鍕箾閺夋垶鍤€濠?濠电儑缍€缁偓绔熸繝鍥ㄦ櫖濠㈣泛鐗冮崑鎾存媴缁嬭法绠掗柣鐘差儏閸熻櫕绔熸繝鍥ㄦ櫖闁割偓绲介鎼佹煛鐎ｎ偆鐭庨柟?闂?
  闂?缂?濠?闂佹椿鍘奸崯鍧楀焻閻戣姤鏅璺虹墐閸嬫挻鎷呴崫銉︽喕婵炶揪绲鹃幐璇参涘畝鍕ュù锝囶焾瀵潡鎮橀悙鈺佷壕闁诲孩绋掗〃鍛般亹閸ф鏅柛顐犲灪瑜版盯鏌?闂佸搫绉村ú銈夊闯?婵?闂佺粯顨堥幊鎾诲Φ閸ヮ剚鏅€光偓閸曘劌浜炬慨妯虹－缁犳牠鎮?  Text/TextField/Dropdown 闂佹眹鍔岀€氼垱绂嶉妶澶嬬厒闊洦姊婚埀顒夊灦閺屽懘鎮╅弽绋款槹缁嬪鎷呴崫銉︽緰闂佺粯绮屾惔婊呮濮樿泛违濞撴埃鍋撴繛闂村嵆瀵爼宕归鑲╃畳闁硅壈鎻拋锝囨?  闂佹悶鍎抽崑鐐哄极閸︻厾鍗氭繛鍡楃箳绾惧鏌涜箛鏇ㄥ姕缂佽京娉 闁荤姳绀佹晶浠嬫偪閸℃稑绀傞柕澶堝劚缂嶆捇鏌ㄥ☉娆戔姇闁哄棛鍠栭獮鎴︻敊閻愵剛鐛ラ悷婊呭濞叉粌煤閹稿孩缍囬柟鎯ф噽楠炪垽鏌涜箛鎾冲笭缂侇煈鍓氱粙澶嬫償閵婏富鍚呯紓浣割槷濞村洭顢氶埡鍛強閹煎瓨绋堥崑鎾诲磼濮橆剙浼庨梻?  闂佺顑呯换鎰板Χ閼恒儳鈹嶆繝闈涙閹界娀鏌涢敂鍝勫婵犫偓娴兼潙鎹?user_data.json闂?- **闂佹悶鍎抽崑鐐哄极閸︻厾鍗?*闂佹寧绋掑畝鎼佸极婵犲喛绱?/ 闂佸憡顨嗗ú婵嬫儊?/ 闁诲海鏁搁崢褔宕ｉ崱娆愬珰闁哄洨鍋涚粊?/ 闁诲孩鍐荤紓姘卞姬閸曨垰绠柕澶堝劜閸熺偤鏌ｉ妸銉ヮ仼闁搞劌缍婂浠嬪Χ閸℃ɑ姣夋繛鎴炴尭閹碱偊宕归棃娑辨桨闁靛鍎遍悘鈺呮⒒?闂佺偨鍎查弻锟犲焵?  闂佸搫顧€缁辨洖煤閻楀牊浜ゆ繛鎴灻?`recycle_bin.json`闂佹寧绋戦悧鎰版儊椤栫偛纭€闂佸灝顑嗛悗顔济归悩鐑樼【閻㈩垼鍋婂畷閿嬶紣娴ｈ櫣顔旈梺浼欑稻閻熴倗鍒掓惔銏㈩浄閹肩补鈧磭浠氶柣鐐寸◤閸旀垵鈻撻敐澶嬪癄闊洢鍎抽獮銏ゆ煙闊彃鍔氶柟璇х節瀵剟宕堕敂绛嬪仺
  缂備礁顦抽褔宕?`recycle_notes/`闂佹寧绋戦¨鈧紒杈ㄧ箘閹峰宕滆閺嬪倸顪冮妶澶嬫锭鐟滅増鐓￠弻鍛村箛椤撶喕鎷梺璇″幑閸ㄥ綊藝閺屻儱违濞达綁鏅插锕傚箹鐎涙ɑ绀€闁搞劌缍婂浠嬪Χ閸℃浠愭繛鎴炴尨閸嬫捇姊哄▎鎯ф灍缂佹棁宕电划姘舵偖鐎电鑰?  閻熸粍濯介褏鑺遍幎钘夌闁绘绮悵鐔兼煛閸愵厼鐓愬褏濞€閹囧煛閸愨晛鈧偤鏌涢幒鏂库枅婵炲懎閰ｅ顒勫炊閿旂瓔鍋ㄩ梺闈涙閸婁粙顢欓弴鐘电＞妞ゆ梹妲掗崢顒勬煕韫囨柨鈻曟俊顐ｆ尦瀹曞爼鎮欑€涙ɑ姣嗙紓浣规⒐閻熴儱鐣甸崱娑樼倞闁绘劖褰冮悡?v1.2.x 闂佺儵鏅涢悺銊ф暜閹绢喖绀嗛柣妯肩帛閻?  闁荤偞绋戞總鏃傛嫻閻旂厧违?- **PDF 闁诲海鏁搁崢褔宕甸銏℃櫖闁割偁鍎茬粊鈺呮煠鏉堛劍鈷掔紓宥咁樀閺?*闂佹寧绋掑畝鎼佸极婵犲喛绱ｆ俊顖滅帛閹烽亶鏌ㄥ☉妯煎闁诡垰鐗婇敍鎰熼崗鑲╃崶/闂備緡鍋勯ˇ鐢稿Υ?缂備焦绋掑褰掋€佸鍥ｅ亾闂堟稒璐￠柛?闁荤喐鐟辩徊楣冩倵娴犲鏅璺虹墐閸嬫挻鎷呯粙璺槹闁荤姴娲ょ粔闈涳耿?  闂佹寧绋戦悧鎰版儊濠靛绾ч柍銉ュ暱楠炪垽鏌ㄥ☉姗嗘Ф闁逞屽厸缁€渚€顢楅悢鍝モ枙闁绘ê鍟胯闂佸憡绋戦…顓犳濮楃帨rkdown 闁哄鍎愰崜姘辨暜閹剧粯鏅慨姗嗗幘閸ㄧ厧螞?闁荤偞绋忛崝宥夋偋?闂佸憡甯楅〃澶愬Υ?閻庢鍠楀ú婊堝极閵堝鏅璺侯槺閻熷繒绱掗銈囧笡婵犫偓娴兼潙鎹?  闁诲海鏁搁崢褔宕甸銏℃櫖婵炲韬琾ortlab + Windows 缂備緡鍨靛畷鐢靛垝閻戞鈻旀い鎾跺枑閻庮噣鎮楀☉娆嶄沪缂傚秴顑夊畷姗€宕ㄩ鐘仧闂佹寧绋戦惌浣烘椤撱垹绀勯柛婵嗗閻?`exports/` 濡ょ姷鍋為崕濂稿吹濠婂牆绀?  闂佺懓鐏氶幐鍝ユ閹达箑违?- **闁诲簼绲绘竟鍫ュ春閸涙潙瑙﹂柛顐ｇ箚鐎?*闂佹寧绋掗懝楣冨春濞戞瑱绱?+ 闂佸憡顨嗗ú婵嬫儊?+ 闂備焦瀵ч悷鈺呫€?闂?闂侀潧妫楅懟顖烆敆閻斿摜鈻曢柣姗嗗枓閸嬫挸顓艰箛鏇狀槱iOS 闂佸憡甯掑Λ娆擃敊瀹€鍕鐟滃苯鈻庨姀銈呯闁搞儯鍔屾惔濠囨煥濞戞ê顨欑紒妞捐兌閹瑰嫰顢涘鍕
  闂佺粯鎸嗛崘顏勭厬闂佺儵鏅濋ˉ鎰板箵椤忓牊鏅鑸电〒楠炪垽鏌熼煬鎻掑姎闁?+ 闂佺懓鐡ㄩ崝妤呭传?闂?闂侀潧妫楅張顒佹叏閵堝宸濆┑鐐茬氨閸嬫挸顓艰箛鏇炶€块梺缁樼懐閸撴盯鎮?AI 闂佺绻堥崕杈亹濞戙垻宓侀悹鍝勬惈瀵娊鏌曢崱妤冪劮妞ゆ梹娲滅槐鏃堫敊鐞涒€充壕鐎广儱鍟犻崑鎾诲磼閻愵亖鍋撴繝鍥у唨?  婵?8 婵＄偑鍊涢～澶愬极瑜版帒鏋佹繛鎴烆殙缁€?5 婵＄偑鍊曠粻宥夊焵椤掆偓閸婄懓螞椤愩倖宕夋い鏍ㄧ矋閺嗙娀鏌涜箛瀣闁稿骸鐡ㄧ粚鍗炩攽閸喐鐣梺绋跨箳閸樠囶敊閹扮増鏅柛顐犲労濞存洖顪冮妶澶嬫锭闁圭儵鏅犻獮鎴濈暋閺夊灝鑰块梺闈涙缁€渚€藝婵犳碍鐒鹃柕濞垮妿閸庢煡寮堕悜鍡楀幐缂佹顦靛畷锝呂旈埀顒佺附閺嶎厼浼犵€广儱绻掔粈鍡涙煏?
### Compatibility

- 闂佸湱顣介崑鎾绘煛閸繍妲规俊顐亰瀹曟繈鎮㈢拠鎻掑箣闂佹寧绋戦悧濠呭暞闂?闂佸憡甯為崗姗€銆?缂備緡鍠楅崕鎶藉箚?闁诲海鏁搁崢褔宕ｉ崱妤婃禆?闁荤姴娲ょ€氼剟宕规惔鈽嗘禆?闂佺缈伴崕閬嶅箟閳ユ剚娴?闂備焦瀵ч悷鈺呫€傛禒瀣厒鐎广儱鎳嶇划?AI 闂佸憡甯楃敮鐔兼儊濠靛鏅璺哄瘨閺€钘夆槈?  婵烇絽娲︾换鍐偓鍨⒐缁嬪顓奸崨顓犵М闂佹寧绋掗惌鏉檃per_questions`闂侀潧妫旂拋顤簅re API 婵炴垶鎸哥€涒晛螞閿曞倸瀚夊璺侯儐濞堝爼鏌熺拠鈥虫灍闁绘顭堥锝堢疀閹捐埖娈梺绋跨箞閸斿矂宕ョ€ｎ兘鍋撻悷鎵暛闁?
## [1.2.6] - 2026-12-08

### Changed 闂?闂佸憡鍑归崜娆愭叏韫囨洘瀚氶柛鈩冾殔閻掕偐鎲搁幏宀婂殭缂併劍濞婂畷銏ゅ及韫囧海鐭掔紓鍌氬暞閸╁﹦妲愬▎鎾宠埞妞ゆ牗鐟ч閬嶆煕閹邦剚鍣介柣銈呮铻ｉ柍銉ョ－閳ь剛鍏橀弫宥囦沪閸欍儱鍨濇繝?閻庢鍠掗崑鎾剁磼閻樻彃鑸圭€规挸妫濋幃?闂?
- **闂佸憡甯炴繛鈧繛鍛叄瀹曟濡搁埡浣稿Г濠碘槅鍨埀顒€纾埀顒勬敱缁嬪鈧綆鍘界粊鏉棵归悪鍛偧闁?*闂佹寧绋掗悺鐚痠stening_media.py` 婵炴垶鎸哥粔鎾疮閳ь剟鏌涢弽褎鍣归柟顖氱墛缁傛帞鎷嬪畷鍥┬紓鍌氬暞閸ㄥ湱鍒掗崜浣瑰磯妞ゆ牗姘ㄧ粣?  闂佹寧绋戝鍞昹lib 婵炴垶鎸搁鍫澝?闂備焦褰冪粔鐑芥儊?hf-mirror 缂備焦妫忛崹鎶藉磻閿濆鏋佺紓鍫㈠Х缁夎偐绱掓径濠庣吋婵炲懎閰ｉ弫宥呯暆閳ь剛鈧?75 闁荤偞绋戦惌澶屾濮樿泛违闁稿本绻勫Σ鏇㈡煕閹烘繂浜濋懚鈺呮煕閵娿儺鍎忕憸鎶婂洤瀚?  faster-whisper-base.en 婵炴垶鎸撮崑鎾斥槈閹垮啩鎮嶇紒杈ㄧ箞濮婃崘绠涢幘鑸垫闁荤喍绀侀幊搴ｂ偓鍨耿瀹曟﹢宕ㄩ婊勭€梺鎸庣☉濠€鐥歵up 闁荤喍绀侀幊搴ㄥ矗?`{app}\models\`闂?  dist 闂佺绻愮粔鎾偩閵娧勫晳闁告侗鍨伴。濂告煕濮橆剛鐏辨繛鍙夊閵囨劙寮撮垾铏唶闁?`models\`闂佹寧绋戦¨鈧紒杈含閹叉挳鏁愰崱娆屽亾閼恒儯浜滈柛婵嗗绾?= 闂佸搫鐗滈崜姘攦閳ь剛绱撻崒娑欏碍闁?闂?闂佸憡鍔曢幊鎰版偪閸℃稑绀堟い鏍ㄧ⊕閹烽亶鏌?  婵炴垶鎸堕崐娑㈠焵椤掆偓閹虫劕鈻撻弴鐘电＝闁惧繗顫夌痪顖炴煙閹帒鍔滃┑顔哄€濋弻銊モ枎閹邦剛鍊掔紓浣插亾婵炲樊浜滃▍銏ゆ偡娴ｅ憡鍣抽柍褜鍓氶弻锟犲焵?*婵炲濮鹃濠勭礊瀹ュ绠氶柛娑卞幖閺嬪苯鈽夐幘鎰佸剶闁稿繑蓱缁嬪顓奸崨顓☆唹闂佺厧鐤囧Λ鍕亹閸屾粍灏庨梺鍨儏閻忔鈧鍠氶幊鎾诲吹椤撶喓鈻旈悗锝庡幗缁?*闂?- **缂備礁顦…宄扳枍?small.en 闂佸憡鐟崹鍫曞焵椤掆偓椤︽媽鍟梺?*闂佹寧绋掗懝鎯ь啅婵犳艾鐭楅柤濂割杺閸熷海绱撻崘鎯ф珝闁革絽鍢查埢鎾垛偓锝庡墯濞堝矂鏌?small.en 闂佺厧顨庢禍婊勬叏閳哄懎鐐婇柣鎰€€閸嬫捇鍩€椤掍胶鈻?  base.en闂佹寧绋掔粙鎺曞暞闂佹悶鍔岄鍕箔閸涙潙绠璺侯槺閻矂鏌?base.en闂佹寧绋戦悧鍡涘船鐎靛摜纾炬い鏇炴缁€鍡涙煏閸℃鈧爼鍩€椤掆偓閼活垳妲愰幋鐐村弿閻庯綆浜滈悗濠氭煛鐎ｎ偄濮傞柍褜鍓欑粔宕囩箔婢舵劕绀冪€广儱鎳庡В澶愭煟濠婂牜鏆掔紒妤€鎳忓顏堟偩鐏炵硶鍋撳Ο鍏煎闁靛牆妫弨閬嶆煏?- **闂佺绻掗崢褔顢欓幇鏉跨睄鐟滃繒妲愰敂閿亾濞戞鎴︽偉閿濆洦濯?*闂佹寧绋掔喊宥呂涢銏犲珘闁绘梻鈷堥弳鏇犵磽閸愭儳鏋ょ紒鎲嬪閳ь剚绋掗敋闁哥喐鎹囧畷妤呭Ψ瑜庨悾?`{"model_bin": ...}` 闂佸搫绉村ú鈺咁敊閸ヮ剚鐓傜€广儱妫欓悡鈧?  闁荤喐鐟ュΛ鏃傛嫻閻旂厧瀚夊璺侯儐濞呭繘鏌曢崱妤€鈧綊顢楀┑瀣鐎广儱妫欓悡鈧梺鍝勭Ф閸樠呮閿熺姴鍐€闁跨喓濮峰畷锝夋煙鐠虹尨榫氱紒缁樼墱閻氶箖鎳￠妶鍥ь槱闁诲孩绋掗…鍫ヮ敋閵堝绀嗛柕鍫濆缁€?婵炴垶鎸哥粔鎾偤閵娾晛鎹?闂佹寧绋戦懟顖氱暤閸℃ɑ濯撮柟绋跨瘎娓氣偓瀹曞湱鈧綆浜為弳姘攽閸屾稑鐏婄紒鈥冲暞鐎电厧顫濋鍐ㄥ⒕
  闂?闂傚倸娲犻崑鎾绘偡閺囨氨顦﹂柛妯荤⊕缁嬪鈧綆鍘界粊浼存偣閸パ勵棞闁糕晛妫楄灒闁炽儱纾埀?缂佺虎鍙庨崰娑㈩敇鐠囧樊娴栭柛鈥崇箚閸嬫捇寮悰鈥充壕闁哄啫娲ㄧ粻瑙勬叏濠垫挾绋绘俊?闂佸搫瀚€涒晛危閹达箑绀冮柛娑卞灣閺嬪倸霉濠婂啯顥＄紒缁樻礈閹茬増鎷呴崷顓熷嬀婵炴垶鎸搁鍫澝?闂佹眹鍔岀€氼參鎮ч幘顔肩倞闁绘瑥鎳愮粈?  闂佸搫鐗滈崜娑欐櫠濡ゅ懎瑙﹂悘鐐靛亾椤ρ兦庨崶璺烘灈妞わ箑寮剁粋宥夊幢濮樿京顔愰梺鍝勵棥閵堝洨鍞撮悗鍨緲鐎氥劑鍩€?- 闂佸憡甯掑ú銈夊垂?闁哄鍎愰崜娆撳疮?缂備緡鍠楅崕鎶藉箚婢跺本濯兼い鎾跺Х閻﹥绻涚紙鐘哄厡闁宠鍚嬬粙澶嬫償閵忊槄绱楅梺鍝勭墕椤︻垶鎮块崟顖涘仢闁哄娉曢弳姘舵煕韫囧濡虹紒鏃€鎸抽幊娑欐綇閸撗咁槷婵炲濮撮幊蹇氬暞闂佹悶鍔岄鍫ョ嵁韫囨稑鐭楅柡宥冨妽閻撴瑧鈧鍠栫换鎴﹀极閸忚偐鈻旈柧蹇曟嚀閸ら亶鏌￠崼顐㈠婵犫偓閹绢喖违?
## [1.2.5] - 2026-12-07

### Changed

- **ASR model bundled with the installer (restore "works out of the box")**:
  the listening drill previously required a one-time model download
  (default `small.en`, ~461 MB from hf-mirror) before the first analysis;
  on machines where the download kept failing the drill was unusable.
  - The Setup installer now ships `faster-whisper-base.en` (139 MB) into
    `{app}\models\faster-whisper-base.en\`; the model resolution order is
    app-data cache 闂?bundled copy 闂?(legacy) download fallback, so a fresh
    install transcribes immediately with zero network access.
  - `DEFAULT_MODEL` switched from `small.en` to `base.en`; the model picker
    keeps `small.en` as an explicit opt-in (download dialog only appears for
    non-bundled models).
  - `listening_media.py` gains `bundled_model_dir()` / `bundled_files_ok()` /
    `model_available()`; `analyze_audio` reports whether the bundled copy was
    used; UI wording updated ("閻庣懓鎲¤ぐ鍐潩閵娧呯＜妞ゅ繐娴风粈鍕煕閹邦剚鍣介柣銈呮閺?).

## [1.2.4] - 2026-12-07

### Changed

- **Event-driven bridge wake-up (replaces scheduled-task polling)**: the previous
  design relied on a TeleAgent cron job scanning `ai_bridge/pending` every 5
  minutes 闂?slow (up to 5 min latency), always-on, and out of the user's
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
    is already copied) 闂?or just say it 闂?and the single-run processing starts
    immediately; no 5-minute wait, nothing running in the background.
  - Import/notes score dialogs updated to the new wording; the trigger phrase
    is also embedded in the bridge task payload (`trigger` field).
  - Result side is unchanged: the existing 30s done-watchers keep merging
    scores/papers/notes automatically once TeleAgent writes them back.

## [1.2.3] - 2026-12-07

### Changed

- **Fully automatic bridge ("zero manual steps")**: every TeleAgent bridge
  flow is now automatic end to end 闂?no trigger phrases, no manual merges.
  - **Score bridge**: after a paper submit that falls back to the bridge,
    the app polls the done directory every 30s; once TeleAgent writes the
    scores back they are merged into the record automatically and the
    result page refreshes in place (or a toast points to "闂佸憡锚濡銇愰崼鏇炵闁归偊鍠栭幗? if the
    user navigated away). The "闂佸憡鑹鹃悧鍡涙嚐?TeleAgent 闁荤姴娲ょ€氼剟宕? button remains as a
    manual fallback.
  - **Import bridge**: the fallback dialog now reads "閻庤鐡曠亸顏劽归崱妯碱洸?TeleAgent
    闂佹寧绋戦悧鎰板吹濠婂牆绀夐柕濞垮労濡查亶鏌ｉ悙鍙夘棛闁煎灚鍨块弫?, polls done every 30s, auto-merges the parsed paper
    into the library, closes itself and jumps to the exam page.
  - **Note bridge (闁荤姴娲﹀ú鏍х暤鎼达絾鍠嗛柨婵嗘閳?/ 闂備焦瀵ч悷鈺呫€傞崐鐔翠汗闁圭儤姊归幑?**: prompts now say tasks are queued
    and generated automatically; the reports page already reads new
    reports live on open.
- All bridge copy updated to automatic semantics (no more "闂?TeleAgent
  婵炴垶鎼╅崣鈧い鏇楁櫊閸?).

## [1.2.2] - 2026-12-07

### Fixed

- **Import hang on scanned PDFs**: the legacy re-parse path could spin for a
  very long time on garbled text extracted from scanned papers (progress stuck
  around 45% with no way out). When the rules engine fails and no AI gateway
  is configured, the import now raises immediately and hands over to the
  TeleAgent bridge instead of re-parsing the same text a second time.
- **Bounded work**: the rules-engine call (extract + structural parse) now
  runs in a worker thread with a 90s bound, and the legacy parser with a 60s
  bound 闂?the dialog can never hang forever.

### Added

- **TeleAgent client integration ("exe knows where the agent is")**:
  `find_teleagent()` / `launch_teleagent()` in `cetapp/skill_bridge.py`
  detect the TeleAgent desktop client (user override via
  `<data_dir>/agent_path.json` 闂?common install roots 闂?registry uninstall
  entries). After a failed import falls back to the bridge, a dialog with an
  "闂佺懓鐏氶幐鍝ユ?TeleAgent" button opens or focuses the client, with step-by-step
  instructions ("婵犮垼娉涚€氼噣骞冩繝鍥х倞婵炴垶锚瑜板绱掗悪娆忓枤閸ゃ倝鏌涜箛瀣姍闁瑰箍鍨藉畷?). No polling, no background service 闂?  purely user-triggered.

## [1.2.1] - 2026-12-07

### Fixed

- **Import bridge crash**: `ImportPaperView` referenced a non-existent
  `self.store` attribute while writing the TeleAgent parse task after a failed
  import, so the fallback path itself raised
  `'ImportPaperView' object has no attribute 'store'` and the user only saw
  "濠碘剝銇滈崕鑼暜鐎涙顩烽悹鍥ㄥ絻椤倝鏌涢幒鎾垛槈缂傚倹鎸诲鍕綇椤愩儛?. The view now exposes `store` like every other view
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
- **TeleAgent report bridge (闂佺缈伴崕閬嶅箟閳╁啰鈻旀い鎾跺仧婵?** (`cetapp/notes.py`, `views/notes.py`):
  a new "闂佺缈伴崕閬嶅箟? page renders Markdown study reports written by the
  `sjzu-cet-express` skill into `notes/<id>.json` (`cet-teleagent-note/v1`).
  The wrongbook gains a "闂備焦瀵ч悷鈺呫€傞崐鐔翠汗闁圭儤姊归幑? button and each paper card a "闁荤喐鐟辩徊楣冩倵? button;
  both write self-contained `ai_bridge/pending/` note tasks (kind=note,
  note_type=analysis|error) that TeleAgent turns into reports via the skill's
  new `bridge_note.py` (local word-frequency / long-sentence / wrong-item
  draft stats, then curated Markdown), readable in-app via the report center
  with live refresh 闂?no merge, no restart, no network. `write_note_task` /
  `pending_note_tasks` added to `cetapp/skill_bridge.py`; unit tests included.

## [1.1.0] - 2026-12-06

### Added

- **Rules-engine import pipeline** (`cetapp/rules_engine.py`, ported from the
  `sjzu-cet-express` skill engine): three-tier PDF text extraction
  (pdftotext `-layout` 闂?PyMuPDF optional 闂?pypdf), structural parsing with
  precise gaps (question number + line number, never guessed), KEYS grid
  sampling verification, passage splitting, and a converter into
  `cet-glass-paper/v1`. Import now prefers this local, zero-AI, seconds-fast
  path; the previous pypdf+AI pipeline remains as automatic fallback when gaps
  are non-empty (behavior preserved).
- **TeleAgent data bridge** (`cetapp/skill_bridge.py`): when AI is not
  configured, submitting an exam writes a pending writing/translation scoring
  task to `ai_bridge/pending/`. The `sjzu-cet-express` skill (TeleAgent) scores
  it against the CET 15-point rubric and writes `ai_bridge/done/`; scores are
  merged back into history on app startup or via the "闂佸憡鑹鹃悧鍡涙嚐?TeleAgent 闁荤姴娲ょ€氼剟宕?
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 闂佸搫鐗滈崜娆忥耿鐎靛憡鍠嗛柛鏇ㄥ亜閻忕喓鈧鍠楀ú姗€骞栭崫銉﹀枂闁挎繂妫涢埀?from AI 闁荤喐鐟辩徊楣冩倵?闁荤喐鐟ュΛ婊堬綖鎼达絾瀚氶柛鈩冾殔閻?
- Import metadata records the used engine (`rules` / `legacy`) and any gaps.

## [1.0.0] - 2026-11-01

### Added

- Liquid-glass Flet UI with responsive desktop/mobile navigation.
- Full mock exam flow: writing, listening audio, split-pane reading, translation.
- Absolute deadline countdown, autosave/resume, auto-submit, and history.
- AI selection translation with a persistent wordbook.
- AI writing/translation scoring (CET 15-point scale 闂?106.5).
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

> AI闂佹眹鍨婚崰鎰板垂?