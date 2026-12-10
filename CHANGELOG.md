# Changelog

All notable changes to this project are documented here.

## [1.4.6] - 2026-12-10

### Fixed — 安装后提示「识别模型文件缺失」
- 安装包（Inno Setup）现在会把 `models\faster-whisper-base.en` 一并安装到程序目录，
  `bundled_model_dir()` 能按 `exe 同级 models/` 找到模型；重装即可恢复，无需联网。
- `installer/make-installer.ps1` 增加前置检查：`dist\models` 缺失时直接失败，避免再产出
  「不含模型」的安装包。
## [1.4.5] - 2026-12-10

### Fixed 鈥?绮惧惉鎾斁銆屾牸寮忛敊璇€? 鍗′綇涓嶆挱
- 鏂板缁熶竴鎾斁灞?`cetapp/audio_playback.py`锛氬厛鐢?PyAV 璇荤湡瀹炲鍣?缂栫爜锛屽啀浜ょ粰鎾斁鍣紱
  鎾斁涓嶅啀闃诲绛夊緟 `Audio.play()` 杩斿洖锛堣璋冪敤鍦ㄩ儴鍒嗙幆澧冧笅姘镐笉杩斿洖锛夛紝鏀逛负鐢ㄦ挱鏀惧櫒
  鐨?state/position 浜嬩欢纭宸插紑濮嬫挱鏀撅紝褰诲簳娑堥櫎銆岀偣涓€涓嬪氨鍗′綇/璇姤鏍煎紡閿欒銆嶃€?- 鎾斁澶辫触鑷姩杞爜鍏滃簳锛氱敤 PyAV 瑙ｇ爜鎴?PCM WAV锛堢紦瀛樹簬鏁版嵁鐩綍锛夊悗閲嶈瘯涓€娆★紝WAV 鏄?  妗岄潰鎾斁鍣ㄥ繀鐒舵敮鎸佺殑鏍煎紡锛涘け璐ユ椂缁欏嚭鍙搷浣滅殑涓枃鎻愮ず锛堝惈鐪熷疄缂栫爜銆侀噰鏍风巼銆佹椂闀匡級銆?- 绮惧惉椤垫柊澧炪€岄煶棰戣瘖鏂€嶏紝澶辫触鏃跺彲鐩存帴鐪嬪埌鏂囦欢璺緞銆佸鍣?缂栫爜銆侀噰鏍风巼銆佹椂闀裤€?- 淇 `_ensure_audio`/`_play_async` 鏃у疄鐜伴噷鐨勬挱鏀惧櫒澶嶇敤涓庣姸鎬佺珵鎬侀棶棰樸€?- 鎭㈠ `--self-check` 鍏ュ彛锛屾墦鍖呬骇鐗╁彲鍦?CI 涓嚜妫€鍏ㄩ儴杩愯鏃朵緷璧栥€?
## [1.4.1] - 2026-12-08

### Changed 閳?閸愬懐鐤嗙拠宥呯氨閹碘晛鍘栭懛鍐茬暚閺佹潙銇囩痪鑼额潐濡?
- **缁傝崵鍤庣拠宥呯氨閸ユ稓楠?1842 閳?4031 鐠囧稄绱濋崗顓犻獓 1350 閳?2605 鐠?*閿涘牆鎮庣拋锛勫 6.6k 鐠囧秵娼敍澶涚窗
  - 閺佺増宓佸┃鎰剁窗[ECDICT](https://github.com/skywind3000/ECDICT)閿涘湣IT閿涘鑵戠敮?`cet4`/`cet6`
    婢堆呯堪閺嶅洨顒烽惃鍕槤閺夆槄绱濋崣鏍у従闂婅櫕鐖?鐠囧秵鈧?娑擃厽鏋冮柌濠佺疅鐎涙顔岄敍?  - 鐎涙﹢鍣洪弽绋跨妇鐠囧秴绨遍敍鍧癹zu-cet-express 閸氬本绨?1842/1350閿?*閸樼喐鐗辨穱婵堟殌**閳ユ柡鈧棁鐦濋弽纭呯槤缂傗偓閵?    娑撳顣介妴渚€鐝０?娑擃參顣?娴ｅ酣顣舵０鎴犻獓娑撳孩妫﹂張澶嬪笓鎼村繐鍙忛柈銊ょ瑝閸欐﹫绱濋妴宀勭彯妫版垼鐦?1500閵嗗秴顕遍崙铏圭波閺嬫粈绗夐崣姗堢幢
  - 閺傛澘顤冩径褏缈扮拠宥夘暥缁狙勭垼閵嗗苯銇囩痪灞傗偓宥忕礉閹烘帒绨崗婊冪俺閸︺劋缍嗘０鎴滅閸氬函绱欐稉宥嗗皨閸楃娀鐝０鎴烆渷閿涘绱濋弻銉ㄧ槤妞?    瀵拌姤鐖ｅ锝呯埗閺勫墽銇氶敍娑樺彋缁狙勬煀婢х偠鐦濆鎻掍粵鐠恒劎楠囬崢濠氬櫢閿涘牅绗岄崶娑氶獓闁插秴顦查懓鍛瑝闁插秴顦插ǎ璇插閿涘绱?  - 鐠囧秵娼崘鍛箵闁插秵鐗庢宀勨偓姘崇箖閿涘牆銇囩亸蹇撳晸娑撳秵鏅遍幇鐕傜礆閿涘矂鍣存稊澶婂敶閻ㄥ嫬顦跨悰?鐎涙娼版潪顑跨疅瀹告彃甯囬獮鐐解偓?
## [1.4.0] - 2026-12-08

### Changed 閳?AI 鐠嬪啰鏁ら崣宀勨偓姘朵壕閿涙艾顕遍崗?鐟欙絾鐎?闁挎瑩顣?鐠囧嫬鍨庡褰掆偓澶嬪濡楀棴绱橳eleAgent vs 婢舵牠鍎?AI閿?
- **闁岸浜鹃柅澶嬪濡?*閿涘牊鏌?`channel.py`閿涘绱扮€电厧鍙嗙拠鏇炲祹閵嗕浇鐦崡鐤掗弸鎰┾偓渚€鏁婃０妯虹秺缁剧偨鈧椒姘﹂崡?  鐠囧嫬鍨庨敍鍫濆晸娴?缂堟槒鐦ч敍澶婃磽缁槒鐨熼悽銊х埠娑撯偓閸忓牆鑴婇妴宀勨偓澶嬪婢跺嫮鎮婇弬鐟扮础閵嗗秮鈧柡鈧?  - **TeleAgent 婢跺嫮鎮婇敍鍫熷腹閼芥劧绱濋梾蹇旀閸欘垳鏁ら敍?*閿涙碍閮ㄩ悽銊ュ斧濡椼儲鏌熷蹇ョ礄閽€?pending 娴犺濮?    閳?閼奉亜濮╅崬銈夊晪鐎广垺鍩涚粩?閳?鐟欙箑褰傜拠顓㈩暕婵夘偄澹€鐠愬瓨婢橀敍灞界穿鐎佃偐鐭樼拹鏉戝絺闁緤绱氶敍宀冾攽娑撹桨绗夐崣姗堢幢
  - **婢舵牠鍎撮柊宥囩枂 AI 婢跺嫮鎮?*閿涙瓱xe 閸愬懐鐤?AI 闁炬崘鐭鹃敍?*AI 閺堫亪鍘ょ純顔芥闁銆嶇純顔句紗**
    閿涘牏浼嗛弰?+閵嗗本婀柊宥囩枂閵嗗秴绐橀弽?+閵嗗苯骞撻柊宥囩枂 AI閵嗗秵瀵滈柦顕嗙礆閵?- **鐎电厧鍙嗛柧鎹愮熅閺€褰掆偓?*閿涘潉views/import_paper.py` + `pdf_import.py`閿涘绱?  - 閸掔娀娅?閺堫剙婀寸憴鍕灟瀵洘鎼告导妯哄帥"閻ㄥ嫰绮拋銈咁嚤閸忋儴鐭惧鍕剁礄`build_imported_paper` 閺傛澘顤?    `use_rules` 閸欏倹鏆熼敍灞筋嚤閸忋儵銆夐崶鍝勭暰娴?`False`閿涙稒膩閸фぞ绗岄崡鏇熺ゴ娣囨繄鏆€娓?CLI 閼奉亝顥呴敍澶涚幢
  - 闁?TeleAgent閿涙瓪_import_via_teleagent` 缁斿宓嗛拃鑺ニ夋禒璇插+閸炪倝鍟?濡椼儱绱╃€电厧鑴婄粣?    閿涘牆鎯?done 鏉烆喛顕楅懛顏勫З閸忋儱绨遍敍澶涚幢
  - 闁顦婚柈?AI閿涙俺铔?pypdf 閹绘劕褰?+ 鐟欏棜顫?OCR + `parse_cet_text` + AI 缁涙梹顢?
    鐟欙絾鐎?閼煎啯鏋冩晶鐐插繁閿?*婢惰精瑙︽稉宥呭晙閼奉亜濮╅拃鑺ニ?*閿涘本褰佺粈鐑樻暭闁?TeleAgent閵?- **娴溿倕宓庣拠鍕瀻閺€褰掆偓?*閿涘潉views/paper_exam.py`閿涘绱扮涵顔款吇娴溿倕宓庢稉鏃€婀佹稉鏄忣潎妫版ü缍旂粵鏃€妞?  瀵綊鈧岸浜惧鍡幢TeleAgent=鐠囧嫬鍨庢禒璇插閽€鑺ニ夐敍鍫熸拱鏉烆喗娈忕拋?0 閸掑棴绱濋崘娆忔礀閼奉亜濮╅崥鍫濊嫙閿涘绱?  婢舵牠鍎?AI=閺堫剚婧€ 15 閸掑棗鍩楃拠鍕瀻閿涘牆宕熸０妯恒亼鐠愩儰绮涢懛顏勫З鏉烆剚藟閸忔粌绨抽敍澶涚幢鐡掑懏妞傞懛顏勫З娴溿倕宓?  娣囨繃瀵旈懛顏勫З濡€崇础閿涘湏I 閸欘垳鏁ら埆鎵怚閿涘苯鎯侀崚娆戞纯閹恒儴鎯ゅ銉礆閿涙稒妫ゆ稉鏄忣潎妫版ü绗夊瑙勵攱閵?- **鐠囨洖宓庣憴锝嗙€?闁挎瑩顣借ぐ鎺旀捈閺€褰掆偓?*閿涘潉paper_exam.py` + `wrongbook.py` +
  閺?`ai_notes.py`閿涘绱伴柅澶婎樆闁?AI 閺冨墎鏁遍張顒佹簚 AI 閻╁瓨甯撮悽鐔稿灇 Markdown 閹躲儱鎲￠敍?  鐎涙ê鍙?`notes/`閿涘牅绗岄幎鈧懗鑺ニ夋禍褏澧块崥灞剧€敍灞惧Г閸涘﹪銆夐崡铏閸欘垵顕伴敍瀹峠enerated_by`=
  婢舵牠鍎撮柊宥囩枂 AI閿涘鈧?
### Changed 閳?閸掓帟鐦濈紙鏄忕槯閺€閫涜礋姒х姵鐖ｉ梽鍕箮鐏忓繒鐛ラ敍鍫滅矌婢舵牠鍎?AI閿?
- `app.py`閿涙岸鈧鑵戦弬鍥ㄦ拱閸氬簼绗夐崘宥呰剨閸忋劌鐫?BottomSheet閿涘本鏁兼稉?**overlay 濞搭喖鐪扮亸蹇曠崶**閿?  `Win32 GetCursorPos + ScreenToClient + GetDpiForWindow` 閸欐牠绱堕弽鍥偓鏄忕帆閸ф劖鐖?  鐎规矮缍呴敍鍫ｇ珶缂傛鍤滈崝銊ャ仚閸欐牭绱濋棃?Windows/閹恒垺绁存径杈Е闁偓閸ョ偟鐛ラ崣锝勮厬闁煉绱氶敍姹欼 閺堫亪鍘ょ純顔兼躬鐏忓繒鐛?  閸愬懐绮伴崙鎭掆偓灞藉箵闁板秶鐤?AI閵嗗秴鍙嗛崣锝忕幢缂堟槒鐦ф径杈Е鐏忓繒鐛ラ崘鍛Г闁挎瑱绱?0 缁夋帗妫ら幙宥勭稊閼奉亜濮╅崗鎶芥４閵?  閿涘牆鍑＄€圭偞绁?Flet 1.0.5 `page.overlay` + `Container(left/top)` 缂佹繂顕€规矮缍呴悽鐔告櫏閵嗗偊绱?
### Added 閳?閺屻儴鐦濋敍鍫濐劅娑旂娀銆夌粭顒€娲撳▓纰夌礆+ 鐠囧秴绨辩€电厧鍤?
- **閸愬懐鐤嗛崶娑樺彋缁狙嗙槤鎼?*閿涘牊鏌?`cetapp/vocab.py` + `assets/vocab/*.csv`閿涘绱?  CET4 1842 鐠?/ CET6 1350 鐠囧稄绱欓崥顐︾叾閺?鐠囧秵鈧?闁插﹣绠?鐠囧秵鐗寸拠宥囩磻/娑撳顣?妫版垹楠囬敍澶涚礉
  閸忋劎顬囩痪鍖＄幢CSV 娑?sjzu-cet-express 閹垛偓閼宠棄鎮撳┃鎰┾偓?- **閺屻儴鐦濋崚鍡橆唽**閿涘牊鏌?`views/dictionary.py`閿涘苯顒熸稊鐘汇€夐弬鏉款杻閵嗗本鐓＄拠宥冣偓宥忕礆閿?  閸撳秶绱戦懕鏃€鍏傞幖婊呭偍 閳?鐠囧秵娼崡鈽呯礄妫版垹楠?缁狙冨焼瀵拌姤鐖ｉ妴渚€鍣存稊澶堚偓浣界槤閺嶅箍鈧椒瀵屾０姗堢礆閳?閸旂姴鍙嗛崡鏇＄槤閺堫剨绱?  閵嗗瓑I 娓氬褰炴稉搴㈡烦閻㈢喕鐦濋妴宥忕礄閺?`ai_agent.word_details`閿涘奔鑵戦懟鍙樼伐閸?濞插墽鏁撶拠宥嗘閿涘绱?  AI 閺堫亪鍘ょ純顔芥閹稿鎸崇純顔句紗楠炶泛绱╃€佃壈顔曠純顔衡偓?- **鐠囧秴绨辩€电厧鍤?*閿涘牆宕熺拠宥嗘拱妞ょ偣鈧矁鐦濇惔鎾愁嚤閸戞亽鈧秷褰嶉崡鏇礆閿涙艾顕遍崙鐑樺閺堝娲撶痪?閸忣厾楠囬崡鏇＄槤
  閿?842/1350閿涘鈧礁娲撶痪褔鐝０鎴ｇ槤 1500閵嗕礁鍙氱痪褔鐝０鎴ｇ槤 1500閿涘牓鐝０鎴滅喘閸忓牆褰囩搾?1500閿?  閸忣厾楠囬崗銊╁櫤 1350閿涘绱盪TF-8-BOM CSV 閳?`<閺佺増宓侀惄顔肩秿>/exports/`閿涘苯顕遍崙鍝勬倵閼奉亜濮╅幍鎾崇磻閵?
### Fixed

- Flet 1.0.5 閸忕厧顔愰敍姝歅opupMenuItem` 闂団偓閻?`content=`閿涘牅绗夐弨顖涘瘮 `child`/`text`閿涘鈧?
## [1.3.0] - 2026-12-08

### Added 閳?鐠佸墽鐤嗙化鑽ょ埠 / 閸ョ偞鏁圭粩?/ PDF 鐎电厧鍤?/ 閼昏鐏夋搴ㄥ櫢鐠佹崘顓搁敍鍫濆閼充粙娴傞崚鐘虫暭閿?
- **鐠佹崘顓哥化鑽ょ埠闁插秵鐎敍鍦損ple 缁犫偓缁撅箓顥撻敍?*閿涙瓪theme.py` 闁插秴鍟撴稉鎭掆偓灞炬た娴犮倗澧濋妴宥嗙仸閺?閳ユ柡鈧?  娴犮倗澧濇潻鎰攽閺冭泛褰查幑顫礉`apply()` 閹跺﹥鏌婇懝鍙夋緲閸氬本顒為崘娆忔礀閹碘偓閺堝鍑￠崝鐘烘祰鐟欏棗娴樺Ο鈥虫健閿?  閹广垼鍋嗛崡铏閻㈢喐鏅ラ妴浣规￥闂団偓闁插秴鎯庨妴鍌涚ガ閼?濞ｈ精澹婇崣灞艰厬閹嗗閺?鑴?6 缂佸嫬宸辩拫鍐閿?  缁绢垵澹婇棃?+ hairline 閸掑棗澹?+ iOS 缁崵绮洪懝鑼畱閺傛壆绮嶆禒璺侯樆鐟欏偊绱欓幐澶愭尦/鐎佃壈鍩?閸楋紕澧?
  閸掑棙顔岄幒褌娆㈤崗銊╁劥闁插秶绮敍澶涚礉缁愭褰涢弽鍥暯閺嶅繗绐￠梾蹇旀閺嗘ぜ鈧?- **鐠佸墽鐤嗙化鑽ょ埠閿涘牊鏌婃い鐢告桨閿?*閿涙艾顦荤憴鍌浤佸蹇ョ礄濞村懓澹?濞ｈ精澹婇敍澶堚偓浣稿繁鐠嬪啳澹婇敍鍫ｅ閺嬫粏鎽?闂?
  闂?缁?濮?閻啿鈪烽敍澶堚偓浣哥摟娴ｆ挻妫岄妴浣稿弿鐏炩偓鐎涙褰块敍鍫㈡彛閸?閺嶅洤鍣?婢?閻楃懓銇囬敍宀勨偓姘崇箖鐎?  Text/TextField/Dropdown 閻ㄥ嫯浜ら柌蹇旂€柅鐘核夋稉浣哥杽閻滃府绱氶妴渚€娼伴弶鍨繁鎼达讣绱?  閸ョ偞鏁圭粩娆忕磻閸忕绱盇I 鐠佸墽鐤嗛崗銉ュ經閿涙稒鏆熼幑顔炬窗瑜版洜娲挎潏鎾呯幢閸忓厖绨稉搴ㄦ缁変浇顕╅弰搴涒偓鍌氬弿闁?  閸嬪繐銈芥穱婵嗙摠閸︺劍婀伴崷?user_data.json閵?- **閸ョ偞鏁圭粩?*閿涙岸鏁婃０?/ 閸楁洝鐦?/ 鐎电厧鍙嗙拠鏇炲祹 / 鐎涳缚绡勯幎銉ユ啞閻ㄥ嫬鍨归梽銈嗘暭娑撳搫鍨靛銉ュ灩闂?閳ユ柡鈧?  閺夛紕娲版潻娑樺弳 `recycle_bin.json`閿涘牐鐦崡閿嬫瀮娴犺泛甯崷棰佺箽閻ｆ瑤绮庢禒搴″灙鐞涖劑娈ｉ挊蹇ョ幢閹躲儱鎲￠弬鍥︽
  缁夎鍙?`recycle_notes/`閿涘绱濈拋鍓х枂妞ら潧褰查柅鎰蒋閹垹顦查妴浣镐氦鎼存洖鍨归梽銈嗗灗娑撯偓闁款喗绔荤粚鐚寸幢
  瑜拌绨抽崚鐘绘珟閺冭埖澧犻悧鈺冩倞閸掔娀娅庨弬鍥︽閵嗗倽顔曠純顔昏厬閸忔娊妫撮崶鐐存暪缁旀瑥宓嗛崶鐐插煂 v1.2.x 閻╁瓨甯撮崚鐘绘珟
  鐞涘奔璐熼妴?- **PDF 鐎电厧鍤敍鍫ユ祩閼辨梻缍夐敍?*閿涙岸鏁婃０妯绘拱閿涘牆鎯堟０妯兼窗/闁銆?缁涙梹顢嶇€靛湱鍙?鐟欙絾鐎介敍澶堚偓浣稿礋鐠囧秵婀?  閿涘牐鐦濋弶鈥冲幢閿涘鈧礁顒熸稊鐘冲Г閸涘绱橫arkdown 鏉烆剚甯撻敍姘垼妫?鐞涖劍鐗?閸掓銆?瀵洜鏁ら敍澶夌瑏缁粯婀伴崷?  鐎电厧鍤敍娉乪portlab + Windows 缁崵绮烘稉顓熸瀮鐎涙ぞ缍嬮崘鍛サ閿涘矁绶崙鍝勫煂 `exports/` 楠炴儼鍤滈崝?  閹垫挸绱戦妴?- **鐎佃壈鍩呴崥鍫濊嫙**閿涙艾鍩涙０?+ 閸楁洝鐦?+ 闁挎瑩顣?閳?閵嗗苯顒熸稊鐘偓宥忕礄iOS 閸掑棙顔岄幒褌娆㈤崚鍥ㄥ床閿涘奔绗佺捄顖滄暠
  閻撗冪埗閻╃鎻敍澶涚幢閹躲儱鎲?+ 閹存劗鍝?閳?閵嗗本濮ら崨濞库偓宥忕幢閻欘剛鐝?AI 閸忋儱褰涢獮璺哄弳閵嗗矁顔曠純顔衡偓宥冣偓鍌炪€婇弽?  娴?8 妞よ鏁归弫娑楄礋 5 妞ゅ箍鈧倹妫捄顖滄暠閸忋劑鍎存穱婵堟殌閸忕厧顔愰敍鍫ヮ浕妞ら潧鎻╅幑宄板幢閵嗕礁顦婚柈銊ㄧ儲鏉烆兛绗夐崣妤€濂栭崫宥忕礆閵?
### Compatibility

- 閹碘偓閺堝妫崝鐔诲厴閿涘牊膩閼?閸掔兘顣?缁儳鎯?鐎电厧鍙嗗?鐠囧嫬鍨庡?閹躲儱鎲″?闁挎瑩顣介柌宥呬粵/AI 閸掓帟鐦濋敍澶庮攽娑?  娣囨繃瀵旀稉宥呭綁閿涙矖paper_questions`閵嗕讣tore API 娑撳孩妫﹂張澶嬫殶閹诡喗鐗稿蹇撶暚閸忋劌鍚嬬€瑰箍鈧?
## [1.2.6] - 2026-12-08

### Changed 閳?閸氼剙濮忕拠鍡楀焼瑜拌绨抽崢鏄忎粓缂冩埊绱欓崬顖欑閸愬懐鐤嗗Ο鈥崇€烽敍灞句划婢?瀵偓缁犲崬宓嗛悽?閿?
- **閸掔娀娅庨崗銊╁劥濡€崇€锋稉瀣祰娴狅絿鐖?*閿涙瓪listening_media.py` 娑撳秴鍟€閸栧懎鎯堟禒璁崇秿缂冩垹绮剁捄顖氱窞
  閿涘澆rllib 娑撳娴?闁插秷鐦?hf-mirror 缁旑垳鍋ｉ弫缈犵秼缁夊娅庨敍宀€瀹?75 鐞涘矉绱氶妴鍌濈槕閸掝偅膩閸ㄥ褰ч張?  faster-whisper-base.en 娑撯偓娑擃亷绱濋梾蹇撶暔鐟佸懎瀵橀崘鍛枂閿涘湯etup 鐟佸懎鍙?`{app}\models\`閿?  dist 閸忓秴鐣ㄧ憗鍛閸氬瞼娲拌ぐ鏇″殰鐢?`models\`閿涘绱辩憴锝嗙€芥い鍝勭碍 = 閺堫剚婧€缂傛挸鐡?閳?閸愬懐鐤嗛崜顖涙拱閿?  娑撱倛鈧懐娈曠紓铏规纯閹恒儲濮ら柨娆愬絹缁€娲櫢鐟佸應鈧柡鈧?*娴犺缍嶉幆鍛枌娑撳鍏樻稉宥呭讲閼宠棄褰傜挧閿嬪灗瀵懓鍤稉瀣祰**閵?- **缁夊娅?small.en 閸欘垶鈧膩閸?*閿涙艾宸婚崣鑼额啎缂冾噣鍣峰▓瀣殌閻?small.en 閼奉亜濮╅崶鐐衡偓鈧稉?  base.en閿涙稒膩閸ㄥ绗呴幏澶夌矌閸?base.en閿涘牆鍞寸純顕嗙礆閵嗗倶鈧苯绱戞慨瀣瀻閺嬫劑鈧秳绗夐崘宥呭毉閻滈绗呮潪鐣屸€樼拋銈嗩攱閵?- **閸忕厧顔愰弮褏绱︾€涙ɑ鐖ｇ拋?*閿涙碍妫張鐔碱暕缂冾喚绱︾€涙ê鍟撻崗銉ф畱 `{"model_bin": ...}` 閺嶅洩顔囬柌宥嗘煀
  鐟欏棔璐熼張澶嬫櫏閵嗗倹顒濋崜宥嗘煀閺嶇厧绱￠弽锟犵崣閹跺﹨绻栫猾鑽ょ处鐎涙顕ら崚銈勮礋"娑撳秴鐡ㄩ崷?閿涘苯宓嗘担鎸幠侀崹瀣暚婵傛垝绡冩导姘剨
  閸?闂団偓鐟曚礁鍘涙稉瀣祰鐠囧棗鍩嗗Ο鈥崇€?绾喛顓诲鍡忊偓鏂衡偓鏃囩箹濮濓絾妲?閺勫孩妲戦崘鍛枂娴滃棜绻曠憰浣圭湴娑撳娴?閻ㄥ嫭鐗撮崶鐙呯礉
  閺堫剛澧楅崥灞炬娣囶喖顦叉禍鍡氱箹閺壜ょ熅瀵板嫨鈧?- 閸掑洤鍨?鏉烆剙鍟?缁儳鎯夌拋顓犵矊濞翠胶鈻兼稉搴㈡＆閺堝鐤勯悳鏉跨暚閸忋劋绔撮懛杈剧礉娴犲懏膩閸ㄥ骞忛崣鏍ㄦ煙瀵繑鏁兼稉铏瑰嚱閺堫剙婀撮妴?
## [1.2.5] - 2026-12-07

### Changed

- **ASR model bundled with the installer (restore "works out of the box")**:
  the listening drill previously required a one-time model download
  (default `small.en`, ~461 MB from hf-mirror) before the first analysis;
  on machines where the download kept failing the drill was unusable.
  - The Setup installer now ships `faster-whisper-base.en` (139 MB) into
    `{app}\models\faster-whisper-base.en\`; the model resolution order is
    app-data cache 閳?bundled copy 閳?(legacy) download fallback, so a fresh
    install transcribes immediately with zero network access.
  - `DEFAULT_MODEL` switched from `small.en` to `base.en`; the model picker
    keeps `small.en` as an explicit opt-in (download dialog only appears for
    non-bundled models).
  - `listening_media.py` gains `bundled_model_dir()` / `bundled_files_ok()` /
    `model_available()`; `analyze_audio` reports whether the bundled copy was
    used; UI wording updated ("瀹告彃姘ㄧ紒顏庣礄閸愬懐鐤嗛敍?).

## [1.2.4] - 2026-12-07

### Changed

- **Event-driven bridge wake-up (replaces scheduled-task polling)**: the previous
  design relied on a TeleAgent cron job scanning `ai_bridge/pending` every 5
  minutes 閳?slow (up to 5 min latency), always-on, and out of the user's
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
    is already copied) 閳?or just say it 閳?and the single-run processing starts
    immediately; no 5-minute wait, nothing running in the background.
  - Import/notes score dialogs updated to the new wording; the trigger phrase
    is also embedded in the bridge task payload (`trigger` field).
  - Result side is unchanged: the existing 30s done-watchers keep merging
    scores/papers/notes automatically once TeleAgent writes them back.

## [1.2.3] - 2026-12-07

### Changed

- **Fully automatic bridge ("zero manual steps")**: every TeleAgent bridge
  flow is now automatic end to end 閳?no trigger phrases, no manual merges.
  - **Score bridge**: after a paper submit that falls back to the bridge,
    the app polls the done directory every 30s; once TeleAgent writes the
    scores back they are merged into the record automatically and the
    result page refreshes in place (or a toast points to "閸樺棗褰堕幋鎰摋" if the
    user navigated away). The "閸氬牆鑻?TeleAgent 鐠囧嫬鍨? button remains as a
    manual fallback.
  - **Import bridge**: the fallback dialog now reads "瀹歌尪娴嗘禍?TeleAgent
    閿涘牐鍤滈崝銊ヮ槱閻炲棔鑵戦敍?, polls done every 30s, auto-merges the parsed paper
    into the library, closes itself and jumps to the exam page.
  - **Note bridge (鐠囨洖宓庣憴锝嗙€?/ 闁挎瑩顣借ぐ鎺旀捈)**: prompts now say tasks are queued
    and generated automatically; the reports page already reads new
    reports live on open.
- All bridge copy updated to automatic semantics (no more "閸?TeleAgent
  娑擃叀顕╅垾?).

## [1.2.2] - 2026-12-07

### Fixed

- **Import hang on scanned PDFs**: the legacy re-parse path could spin for a
  very long time on garbled text extracted from scanned papers (progress stuck
  around 45% with no way out). When the rules engine fails and no AI gateway
  is configured, the import now raises immediately and hands over to the
  TeleAgent bridge instead of re-parsing the same text a second time.
- **Bounded work**: the rules-engine call (extract + structural parse) now
  runs in a worker thread with a 90s bound, and the legacy parser with a 60s
  bound 閳?the dialog can never hang forever.

### Added

- **TeleAgent client integration ("exe knows where the agent is")**:
  `find_teleagent()` / `launch_teleagent()` in `cetapp/skill_bridge.py`
  detect the TeleAgent desktop client (user override via
  `<data_dir>/agent_path.json` 閳?common install roots 閳?registry uninstall
  entries). After a failed import falls back to the bridge, a dialog with an
  "閹垫挸绱?TeleAgent" button opens or focuses the client, with step-by-step
  instructions ("婢跺嫮鎮婇崶娑樺彋缁狙冾嚤閸忋儰鎹㈤崝?). No polling, no background service 閳?  purely user-triggered.

## [1.2.1] - 2026-12-07

### Fixed

- **Import bridge crash**: `ImportPaperView` referenced a non-existent
  `self.store` attribute while writing the TeleAgent parse task after a failed
  import, so the fallback path itself raised
  `'ImportPaperView' object has no attribute 'store'` and the user only saw
  "濡椼儲甯存禒璇插閸掓稑缂撴径杈Е". The view now exposes `store` like every other view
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
- **TeleAgent report bridge (閹躲儱鎲℃稉顓炵妇)** (`cetapp/notes.py`, `views/notes.py`):
  a new "閹躲儱鎲? page renders Markdown study reports written by the
  `sjzu-cet-express` skill into `notes/<id>.json` (`cet-teleagent-note/v1`).
  The wrongbook gains a "闁挎瑩顣借ぐ鎺旀捈" button and each paper card a "鐟欙絾鐎? button;
  both write self-contained `ai_bridge/pending/` note tasks (kind=note,
  note_type=analysis|error) that TeleAgent turns into reports via the skill's
  new `bridge_note.py` (local word-frequency / long-sentence / wrong-item
  draft stats, then curated Markdown), readable in-app via the report center
  with live refresh 閳?no merge, no restart, no network. `write_note_task` /
  `pending_note_tasks` added to `cetapp/skill_bridge.py`; unit tests included.

## [1.1.0] - 2026-12-06

### Added

- **Rules-engine import pipeline** (`cetapp/rules_engine.py`, ported from the
  `sjzu-cet-express` skill engine): three-tier PDF text extraction
  (pdftotext `-layout` 閳?PyMuPDF optional 閳?pypdf), structural parsing with
  precise gaps (question number + line number, never guessed), KEYS grid
  sampling verification, passage splitting, and a converter into
  `cet-glass-paper/v1`. Import now prefers this local, zero-AI, seconds-fast
  path; the previous pypdf+AI pipeline remains as automatic fallback when gaps
  are non-empty (behavior preserved).
- **TeleAgent data bridge** (`cetapp/skill_bridge.py`): when AI is not
  configured, submitting an exam writes a pending writing/translation scoring
  task to `ai_bridge/pending/`. The `sjzu-cet-express` skill (TeleAgent) scores
  it against the CET 15-point rubric and writes `ai_bridge/done/`; scores are
  merged back into history on app startup or via the "閸氬牆鑻?TeleAgent 鐠囧嫬鍨?
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 閺堫剙婀寸憴鍕灟瀵洘鎼哥憴锝嗙€?from AI 鐟欙絾鐎?鐟欏棜顫庣拠鍡楀焼.
- Import metadata records the used engine (`rules` / `legacy`) and any gaps.

## [1.0.0] - 2026-11-01

### Added

- Liquid-glass Flet UI with responsive desktop/mobile navigation.
- Full mock exam flow: writing, listening audio, split-pane reading, translation.
- Absolute deadline countdown, autosave/resume, auto-submit, and history.
- AI selection translation with a persistent wordbook.
- AI writing/translation scoring (CET 15-point scale 閳?106.5).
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

> AI閻㈢喐鍨?