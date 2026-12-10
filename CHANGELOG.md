# Changelog

All notable changes to this project are documented here.

## [1.4.9] - 2026-12-10

### Fixed
- 精听拖动进度条报 `'PlaybackSession' object has no attribute '_fallback_active'`：
  `PlaybackSession.__init__` 里补上 `_fallback_active` / `_fallback_task` 初始化，
  正常（flet）模式下拖动不再抛错；新增回归测试覆盖 seek 调用。
## [1.4.8] - 2026-12-10

### 绮惧惉
- **鏆傚仠/鍋滄鐪熸鐢熸晥**锛氬仠姝㈡椂鍏堝仠 fallback銆佸啀鍋?flet 鎾斁鍣紝鏈€鍚庣Щ闄?Audio 鏈嶅姟锛?  涓嶄細鍑虹幇銆岃繘搴︽潯鍋滀簡浣嗗０闊宠繕鍦ㄦ斁銆嶃€?- **涓€鏉℃挱瀹屽氨鍋?*锛屼笉鍐嶈嚜鍔ㄦ帴鐫€鏀句笅涓€娈靛璇濓紱鐘舵€佹樉绀恒€屾湰鏉℃挱鏀惧畬姣曘€嶃€?- **杩涘害鏉″彲鎷栧姩**锛氭崲鎴?Slider锛屾嫋鍔ㄦ椂鏄剧ず鐩爣鏃堕棿锛屾澗鎵嬪悗璺冲埌璇ヤ綅缃户缁挱鏀俱€?- **鏂板銆岄鐩€夐」銆嶅紑鍏?*锛氭墦寮€鍚庢寜闊抽閲岃鍑虹殑棰樺彿锛堝 Questions 1 to 4锛夊尮閰嶈瘯鍗烽鐩紝
  鏄剧ず棰樺共涓?A/B/C/D 閫夐」銆?
### 妯¤€?- **涓嶅啀鑷姩鎾斁鍚姏**锛氳繘鍏ュ惉鍔涘悗鏄剧ず銆屽紑濮嬫挱鏀惧惉鍔涖€嶆寜閽紝鐐瑰嚮鍚庢墠寮€濮嬶紝缁欒€冪敓鍑嗗鏃堕棿銆?
### 鍏跺畠
- `pyproject.toml` 琛ラ綈椤圭洰鍏冩暟鎹紙姝ゅ墠涓虹┖鏂囦欢锛夈€?## [1.4.7] - 2026-12-10

### Fixed 閳?閾忔碍瀚欓張?/ 閺?Media Foundation 閻滎垰顣ㄩ弮鐘崇《閹绢厽鏂?- 閹躲儵鏁?`MediaEngine error ... 濠碘偓濞茶鍨卞?mediasink 婢惰精瑙 閺冭绱濋弬鏉款杻**閸忕厧顔愬Ο鈥崇础閹绢厽鏂?*閿?  閻?PyAV 鐟欙絿鐖滈幋?PCM WAV閿涘矂鈧俺绻?winmm閿涘潉winsound`閿涘鎸遍弨鎾呯礉鐎瑰苯鍙忔稉宥勭贩鐠?Media Foundation閵?- 缁儳鎯夋稉搴⒛侀懓鍐厴娴兼艾婀＃鏍偓澶嬫尡閺€鎯ф珤婢惰精瑙﹂崥搴ゅ殰閸斻劌鍨忛崚鏉垮悑鐎硅膩瀵骏绱辨潻娑樺/瀵邦亞骞嗛悽鍙樼皑娴犺泛鎯婇悳顖滃殠缁嬪鐤嗙拠銏も攳閸旑煉绱?  娑撳秳绱伴崙铏瑰箛閵嗗奔绔撮惄?00:00閵嗗秶娈戦崡鈩冾劥閵?- 閸忕厧顔愬Ο鈥崇础娑撳褰佺粈鎭掆偓灞炬尡閺€鍙ヨ厬 璺?閸忕厧顔愬Ο鈥崇础閵嗗稄绱濇禒宥呭讲鐠嬪啴鈧喆鈧礁鎯婇悳顖樷偓浣界儲濞堢绱欓悽杈掗惍浣稿棘閺佹澘鐤勯悳甯礆閵?- 閼汇儳閮寸紒鐔衡€樼€圭偞鐥呴張澶夋崲娴ｆ洟鐓舵０鎴ｇ翻閸戦缚顔曟径鍥风礉娴兼碍褰佺粈鐑橆梾閺屻儴娅勯幏鐔告簚婢规澘宕辩拋鍓х枂閵?## [1.4.6] - 2026-12-10

### Fixed 闁?閻庣懓顦抽ˉ濠囧触鎼淬垹绲圭紒鈧幁鎺嗗亾瀹€鍐闁告帩鍋呰啯闁搞劌顑嗛弸鍐╃閸撲礁绻佸鏈电┒閳?- 閻庣懓顦抽ˉ濠囧礌閸滃啰绀処nno Setup闁挎稑顦遍獮鍥捶閵娿倗绐楅柟?`models\faster-whisper-base.en` 濞戞挴鍋撴鐐舵硾閻ｃ劎鎲楅崨顓炵厒缂佸顑呯花顓㈡儎椤旇偐绉块柨?  `bundled_model_dir()` 闁煎疇濮ょ€?`exe 闁告艾鐬兼?models/` 闁瑰灚鍎抽崺灞轿熼垾宕団偓鐑芥晬濞戙垹娅㈤悷浣告噹瀹撳棝宕ｉ娑楀垝濠㈣泛绋勭槐婵嬪籍閻樼粯浠橀柤杈ㄦ⒒缂嶅濡?- `installer/make-installer.ps1` 濠⒀呭仜婵偤宕滃鍥╂瀭婵☆偀鍋撻柡灞诲劵缁辩櫗dist\models` 缂傚倸鎼妵鎴﹀籍閸撲焦绾柟鎭掑劚閵囨垹鎷归妷顖滅闂侇剙鐏濋崢銈夊礃瀹ュ嫰鐛撻柛?  闁靛棗濂旂粭澶愬触椤愶激渚€宕圭€ｃ劉鍋撳鍥ㄧ暠閻庣懓顦抽ˉ濠囧礌閸涱偀鍋?## [1.4.5] - 2026-12-10

### Fixed 闂?缂備緡鍠楅崕鎶藉箚婢舵劕绠绘い鎾跺枑閺夊綊鏌曢崱妤佹拱闁绘顭堥锝堢疀濞戞瑦娅撻柣鐘叉祩閸剟鍩€? 闂佸憡銇涢埀顒冨皺缁夎泛鈽夐幘宕囆ｉ柟?- 闂佸搫鍊瑰姗€路閸愵亞纾奸柣鏂垮椤忛亶鏌熺紒銏犲箺闁哄倷鑳舵禒?`cetapp/audio_playback.py`闂佹寧绋掗懝楣冨储濞戙垺鍋?PyAV 闁荤姴娲╁畷闈涳耿閿涘嫧鍋撻崷顓炰粶妞ゆ梹鍔欏畷?缂傚倸鍊归悧婊堟偉濠婂牊鏅悘鐐舵閺呮瑥霉濠у灝鈧鍒掓导鏉戠妞ゆ挾鍠愰弶褰掓煕閿濆海鍘滅紒?  闂佸湱铏庨崢浠嬪棘娴ｅ湱鈻旂€广儱鎳庨弲娆撴⒒閸愵収鍤欐い顫悼缁灚寰勬繝鍕€€ `Audio.play()` 闁哄鏅滈弻銊ッ洪弽顓熸櫖闁割偓缍嗛崵澶愭偣鐎ｎ亜鏆熼柡浣靛€濆畷鐑藉Ω閳轰礁濮ら梺鍛婂笒濡盯鐛崱妯绘珷闁告剬鍛啴濠殿喗锕㈤弲鑼箔婢跺浜ら柡鍌涘缁€鈧梺鎸庣☉椤р偓缂佽鲸绻堝銊╂焻濞戞粎顦伴梺娲绘娇閸斿秹骞愰柆宥呯哗闁诡垎鍕綔
  闂?state/position 婵炲瓨绮岄鍕枎閵忋垺鍏滄い鏃€顑欓崥鍥┾偓鐟版啞瑜板啰妲愰幋鐐村弿閻庯綆鍋呯亸锟犳煛閳ь剟骞橀崨顖滎槷閻熸粍濯介褏鑺遍崘娴嬫闁割偁鍎查悵鐔兼煏閸℃鐏遍柛瀣剁稻缁嬪鍩€椤掍胶鈻旈悗锝庝簼閻ㄦ垿鏌涘鐑╁亾閼碱剛肖/闁荤姴娴傞崹杈ㄦ叏閵堝鍐€闁绘挸娴风涵鈧梻浣瑰閻熴劑顢氶妶澶娢ョ€广儱鍟犻崑?- 闂佸湱铏庨崢浠嬪棘娴ｇ懓绶為弶鍫亯琚濋梺鐓庮殠娴滄粍鎱ㄩ埡鍌涘妞ゆ帒鍊婚崹鎶芥煕韫囨梻鐭婄紒銊﹀▕閺佸秴顫濇潏銊︽ PyAV 闁荤喐鐟辩徊鍧楁偉濠婂牆绠?PCM WAV闂佹寧绋戦悧蹇曟閿旈敮鍋撳☉娅偐鑺遍鍕瀬闁绘鐗嗙粊锕傛煟閳哄﹤鏋涚紓宥呯Ч閺佸秵寰勬繝鍐ㄢ偓鐢告⒑閹绘帞啸闁伙富鍨辩粙澶愬焵椤掆偓閳诲酣鍩ラ崨顖滎槷WAV 闂?  濠碘剝顨呴惌鍌氼焽娴兼潙绠绘い鎾跺枑閺夊綊鏌涢敐鍐ㄥ缂佺儵鍋撻梺缁樺笩閸╂牠寮鈧獮鎰媴閻戞鏆犻梺鍝勭Ф閸樠呮閿熺姵鏅繛鎴炃滄禍濂告偣閹扳晛鍔滄俊鐐插€荤槐鎺戔枎韫囨挻鐦旈梺鍛婄懐閸ㄩ亶骞栭柨瀣婵犲﹤鎳忛悾鍗炩槈閹垮啫骞楅柡瀣暣楠炴捇骞囬杞扮驳闂佹寧绋戦悧鍡涘箚閸儲鍎戦柣鏃堫棑閺夌晫绱撻崒娑氬⒈闁绘牗绮撴俊瀛樼瑹閳ь剟宕虫导鏉戝唨濡炲楠搁懞鎶芥煏閸℃洜鍔嶆俊鐐插€垮褰掑礌閿涘嫮顦梺?- 缂備緡鍠楅崕鎶藉箚婢跺浜滈柛顭戝亝閻撯偓婵犫拃鍛杭闁逞屽墮閻倿鎮￠懜纰夌矗闁硅揪绲垮Σ姘舵煛閸屻倕骞戦柍褜鍓欑粙鍕濠靛洤绶為弶鍫亯琚濋梺鍝勫暢濞夋稖銇愰弻銉﹀剮閻庢稒锚婢跺秹鏌ｉ鍕靛剰闁糕晛鐭傚顒勫炊閿旂瓔鍋ㄩ柣鐘辫閸ㄦ壆娆㈤悙鍝勎ュù锝呭閸熷洭鏌?缂傚倸鍊归悧婊堟偉濠婂牆违濞撴埃鍋撻柛锝勫嵆瀵姤顦版惔陇濮甸梺闈涙閻掞箑顪冮崒鐐粹拹閻熶降鍊愰崑?- 婵烇絽娴傞崰鏍?`_ensure_audio`/`_play_async` 闂佸搫鍞查崘顏呮緰闂佺粯绮堥崡鎶藉闯閻戣姤鍎嶉柛鏇ㄥ墯鐏忥繝鏌￠埀顒勫箚瑜庨悵銈咁熆鐠鸿櫣肖闁轰降鍊栫粙澶嬫償閿濆憛锕傛煙椤戣儻鍏岄柣婵堟暬楠炩偓濞撴埃鍋撴俊顐ュ煐閿涙劕螣缁洖浜?- 闂佽鍘归崹褰捤?`--self-check` 闂佺绻堥崕杈亹濞戙垺鏅悘鐐村劤閳敻鏌涢弽褎鍣稿Δ鐘叉喘閹囧煛娴ｆ瓕顔夐梺?CI 婵炴垶鎼╅崣鈧柛銈嗙矊铻為柍褜鍓熷畷妤呭Ω閳轰礁濮ら柡澶嗘櫆閸旀﹢銆侀幋锕€绫嶉柡鍫㈡暩鐠愨晠鎮硅閻楁捇鍩€?
## [1.4.1] - 2026-12-08

### Changed 闂?闂備礁鎲￠崝鏇㈠箠閹扮増鍋柛鈩冪懄鐎氭氨鈧箍鍎遍幊鎰潩閵娾晜鐓欑痪鐗埳戝▍鍛存煕濡崵澧甸柟铏洴瀹曟﹢鎳犻浣诡唴闂備浇妗ㄩ悞锕€顭囧▎鎾澄﹂柛銉㈡櫇濡垶鏌ゆ總鍓叉澓婵炲吋鍔栨穱?
- **缂傚倷绀侀崐钘夌暦閻㈢鍚归幖杈剧稻鐎氭氨鈧箍鍎遍幊鎰潩閵娾晜鐓曢柕澶涘閵嗘帒螖?1842 闂?4031 闂佽崵濮村ú銈囩矙閸曨厽顫曟繝闈涱儏缁€鍌涖亜閹捐泛鈻堥柣?1350 闂?2605 闂?*闂備焦瀵х粙鎴︽偋閸℃稑绠栭幖杈剧稻婵ジ鏌ㄥ☉妯侯仼妞?6.6k 闂佽崵濮村ú銈囩矓闂堟侗鐒芥い鏍仦閺咁剙顭块懜鐢点€掔紒?  - 闂備浇妗ㄩ懗鑸垫櫠濡も偓閻ｅ灚鎷呯化鏇熸暊闂佽婢樻晶搴ｇ玻濮婂CDICT](https://github.com/skywind3000/ECDICT)闂備焦瀵х粙鎴濓耿椤ゅ弧闂備焦瀵х粙鎴λ囬鈧幊娆撳箣閻樿櫕娈?`cet4`/`cet6`
    濠电姰鍨归悥銏ゅ川椤栨氨澧梻浣告惈缁夋潙煤閵娾晩鏁嗛柣鎴ｅГ閸庡秹鏌涢弴銊ユ灓婵″眰鍊濋弻鈩冨緞閸℃﹩娼愮紓浣介哺缁诲牆鐣烽敐澶婂唨鐟滃秴顕ラ幘缁樷拻濠电姴鎳忛悵顏堟煟?闂佽崵濮村ú銈囩矓閻㈢鐒?濠电偞鍨堕幖鈺呭储娴犲鍑犻柛鎰靛枟閻撳倸鈹戦悩杈厡闁汇倕鎳橀幃妤€鈽夊▎妯荤暦濡炪倖鏌ㄩ惌鍌炲极?  - 闂佽瀛╃粙鎺楁晝閵忋倕闂繛宸簻閸愨偓缂備礁顑堝▔鏇熶繆閸ヮ剚鍋ｉ柛銉戝憛銏㈢磼閵娾晙鎲鹃柡浣哥Ч瀹曟悂鎯傜粻濡?cet-express 闂備礁鎲￠懝楣冨嫉椤掑倽濮?1842/1350闂?*闂備礁鎲￠…鍥窗閹扮増鍋嬮弶鍫涘妿閳瑰秵绻濋棃娑氬婵?*闂備胶鍋ㄩ崕鏌ュ蓟閿熺姴鐒垫い鎺嶇劍椤ュ棝鏌ｉ敂鐣岀疄鐎殿喚鏅☉鐢稿川椤栨刀鎾剁磽閸屾艾鈧敻宕戦幘缁樼厪?    濠电偞鍨堕幐鎼佲€﹂悜濮愨偓鍌涚鐎ｎ€儱銆掑锝呬壕闂佺粯绻嶉崰妤呮晬?濠电偞鍨堕幖鈺呭矗閸愵喓鈧?濠电偠鎻徊浠嬫煀閿濆鈧倿鎳滅喊澶岀煑闂佺懓顕繛鈧柣娑欐尭閳藉骞橀崘宸妷濠碘槅鍋撶粻鎾愁嚕閸偄绶為悗锝庝簽閻熲晠鏌熼崗鍏肩稇缂佺粯鍔欏畷锝堢疀濞戞瑧鍔搁梺闈涱焾閸婃鎮峰┑瀣厱婵炲棙鍔ч崗顒傜磼鏉堛劎绠炲┑鈩冩綑閻ｆ繈宕熼鐐舵嫬濠碘槅鍋嗘晶妤呭垂婵傚憡鍎?1500闂備線娼уΛ妤冪矓閹绢噮鏁嬮梺顒€绉寸粈鍕煣韫囨挻璐℃繛澶堝灲閺岋紕鈧綆鍋嗛惌鍡欑磼濡も偓椤﹂潧鐣烽敐鍜佹建闁割偁鍨归懓?  - 闂備礁鎼崐鐟邦熆濮椻偓璺柛鎰ㄦ櫅缁剁偟鎲歌箛鏇犵闁规鍠楃€氭氨鈧箍鍎遍ˇ浠嬪汲閵壯呯＜闁绘瑦鐟ョ€氼噣宕规總鍛婄厪闁糕剝顨夌€氫即鏌曢崶褎宸濋柣銉簽娴狅箓宕掑Δ鈧禍鍓р偓骞垮劚缁绘帞绮堟径鎰厵闁绘垶锚缁楁帞绱掗…鎴濆籍鐎规洘顨呴…銊╁礃椤忓啩瀛╅梻渚€娼荤拹鐔煎礉鐎ｎ剛绀婇柛鈩冿公缁憋綁鏌熺€涙鐭屾い鎾存そ閺屾稑顫濋鈧崵杈╃磼鏉堛劎鎳勭紒瀣槸椤撳ジ宕卞Δ鍐╃槏闂備礁鎲￠〃鍫熺箾閳ь剟鏌ｅ┑鎰灍闁挎稒鍔欓獮瀣倻閸℃﹢妲ｉ梻浣瑰缁嬫垿篓閳ь剛绱掓潏銊х疄鐎殿喖顭锋俊鐑藉Ω瑜庤濠?    闁诲骸鐏氭刊鑺ユ叏閵堝鍋夐柨婵嗘媼濞间即鏌ㄥ┑鍡樺櫧闁糕晜顨婇弻锟犲礋椤愨懇鎸冮梺闈涙处瀹€鎼佸极瀹ュ應妲堟俊顖氭惈缂嶅啰绱撴担鍝勭彙闁告洦鍓涢崢鎰節閳封偓閸涱厺鍝楅梺浼欓檮缁诲倿顢欒箛娑樼闁瑰搫绉舵す鎶芥煟閻樺厖鑸柛鏂垮椤ㄣ儵宕堕鈧崒銊モ攽閻樺疇澹樻繛鍛灲閺屻劌鈽夊Ο鐓庮暪缂備焦顨呴惌鍌氱暦鐠鸿　妲堟慨妯哄瀹曟粓姊绘担鐟扮祷缂佸鎸宠棟闁哄被鍎查崵鈧梺鍛婁緱閸撴盯鎮峰┑瀣拺闁圭粯甯炲瓭濡炪倧闄勮ぐ鍐絹闁荤姴娲﹁ぐ鍐綖閿濆鐓ユ繛鎴烇供濡狙呯磼?  - 闂佽崵濮村ú銈囩矓闂堟侗鐒芥い鏍仜缁€鍐煕濞戝崬骞栫紒鐘垫暬濮婃椽骞撻幒鏂濓綁鏌ｅΔ鈧€涒晠銆冮妷銉ф殕闁告洏鍔屾禍鐐叏濡櫣锛嶇紒鐘崇墵閺屻劌鈽夊Ο鐓庮暫闂侀潧娲ゅú銊︾濮濆瞼鐤€闁规崘娅曞▍銏＄箾閹寸偞灏紒澶屾暬瀵煡鏌嗗鍛杸闂佺粯娲栭崐鑽ょ矆閸℃稒鐓ユ繛鎴烆焽閻掓悂鏌涢敐鍛憼缂佸锕ュ鍕節閸屾稒娈介梻浣圭湽閸斿瞼鈧凹鍓熻棟閻犳亽鍔嶉崑?闂佽瀛╃粙鎺椼€冩繝鍌ょ劷闁绘鐗婃慨婊勩亜閹达絾纭堕柣銈呮噽閳ь剛鎳撻幉陇銇愰崘顏呮殰闁搞儺鍓涘畵渚€鏌ｉ幇顖呮帡宕?
## [1.4.0] - 2026-12-08

### Changed 闂?AI 闂佽崵濮撮鍛村疮娴兼潙鏋侀柕鍫濐槸閻鈧厜鍋撻柛鏇樺妼娴滅偓鎱ㄥΟ缁樻瀯濠㈣娲熼弻銊モ槈濞嗘帒顥濆銈嗘礋娴滆泛鐣?闂佽崵鍠愰悷杈╁緤妤ｅ啯鍊?闂傚倷鐒︾€笛囨偡閳哄懌鈧?闂佽崵濮村ú銈団偓姘煎墴瀹曡鎯旈埥鍡楁閻熸粎澧楀濠氬磻閹炬潙绶為悗锝庝憾娴犳潙鈹戦埄鍐炬當婵☆偄顕Σ鎰潨閻斀eAgent vs 濠电姰鍨奸崺鏍偋閻樿纾?AI闂?
- **闂傚倷绶￠崑鍛暆閸涘﹦顩插Δ锝呭暞閻掕顭跨捄渚剰妞ゅ繈鍎叉穱?*闂備焦瀵х粙鎴︽偋婵犲洤钃?`channel.py`闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堛劌顥嬮柍褜鍓涢弫鎼佸储瑜斿畷锝夊幢濞嗘劕鐝伴梺鍝勬川閸嬫稓绮婅ぐ鎺撶厪闁糕剝娲樼粊浼存煟閿旇鐏︾€规洩绻濋幃鍧楊敍閸涱喖娴€殿喗鎮傞獮鍥煘閹傚婵炴挻鍩冮崑鎾绘煛娴ｉ潻鏀婚柨娑欏姇铻ｉ柧蹇撴贡妤旂紓鍌欑婢т粙宕戦妸鈺佺劦妞ゆ垶瀵чˇ閿嬫叏濮楀牏鐣电€?  闂佽崵濮村ú銈団偓姘煎墴瀹曡鎯旈妸锔芥珫闂佸壊鍋呯换鍌炲疾缁嬫５?缂傚倸鍊搁悧濠偽ｉ幒妤佸剨鐟滄棃寮鍡楃窞濠电姴鍟伴敍婵堢磽娓氬洤浜濇俊鍙夊浮閹啴鎮㈤崗鐓庝缓闂侀潧臎閸涱厾鍘峰┑鐐村灦閹告挳宕戦幘缁樼厱闊洦鎸炬晶鏇㈡煠閺夋埊韬┑鈩冩綑閻ｆ繈宕熼妸銉ゅ婵犮垼娉涢鍛搭敂閵夈儺鐔嗛悹鍝勬惈椤忣偊鏌熼纭疯含鐎殿噮鍓熼幃鐑藉箥椤旂虎鏀ㄩ梻渚€娼уΛ妤冪矓椤曗偓閸┾偓妞ゆ帊鐒﹂悡娑㈡煃?  - **TeleAgent 濠电姰鍨煎▔娑氣偓姘煎櫍楠炲啯绻濋崶銊︽珫闂佸壊鍋嗛崰搴ㄦ嚈瑜版帗鐓犻柤鎭掑劚婵呯磼鏉堛劎绠炴慨濠冨礃缁犳盯寮埀顒勊囪閺屾稑鈻庡Ο铏逛化闂佽桨闄嶉崐婵嬪极?*闂備焦瀵х粙鎺斿枈瀹ュ鐒鹃柕濞炬櫆閸嬨劑鏌曟繛鍨姎闁哄們鍕箚婵＄偟鍘ч崝婊堟煛瀹€鈧崰搴敋閿濆牏鐤€闁靛／鍜佹П闂備浇袙閸?pending 濠电偛顕慨楣冾敋瑜庨幈?    闂?闂備胶鍘ч〃搴㈢濠婂嫭鍙忛柍鍝勬噹閼稿綊鏌曢崼婵愭Ц闁哄拋浜幃妤呯嵁閸喚浠鹃梺绯曟櫆缁嬫挾鍒?闂?闂佽崵鍠愰悷杈╃不閹达絻浜归柛灞剧矋鐎氭碍銇勯幘鍗炵労闁哄棙娲栭埞鎴炲緞濡桨绨绘繝銏犲帨閸嬫捇鏌ｉ悩鍐插闁宦板妼椤灝顫滈埀顒勫极瀹ュ洣娌柣锝呯灱閳规盯鏌ｆ惔婵堢シ闁稿鍔欓幆灞轿熼崗鐓庮伕闂佸搫顦伴崹鐢靛緤濞差亝鈷戞い鎰剁磿缁涘繒绱掓潏銊ュ摵闁轰礁绉撮悾婵嬪礃閻愵剚鏉稿┑鐐村灦閹逛礁顩奸妸褏绠斿鑸靛姇閻鎱ㄥΔ鈧悧蹇涚嵁?  - **濠电姰鍨奸崺鏍偋閻樿纾块柟缁㈠枟閻撯偓閻庡箍鍎卞ú銊╁几?AI 濠电姰鍨煎▔娑氣偓姘煎櫍楠?*闂備焦瀵х粙鎺楁偤閻摣 闂備礁鎲￠崝鏇㈠箠閹扮増鍋?AI 闂傚倷鑳堕崑鎾崇暦濮椻偓閹本銈ｉ崘鈺傛珫?*AI 闂備礁鎼悧婊勭椤忓牆鍌ㄩ柕鍫濇川绾剧偓銇勯弮鍥撴い蟻鍥ㄢ拺妞ゆ劑鍩勫Ο鈧梺闈涙缁夊墎妲愰弮鍫晩闁告瑣鍎崇粈?*
    闂備焦瀵х粙鎴︽偋韫囨柨顕遍柛鈩冪☉閸?+闂備線娼уΛ妤呭嫉椤掆偓閿曘垽顢橀姀锛勫帎閻庡箍鍎卞ú銊╁几閸岀偞鐓忛柛鈩冾殘瀛濈紓浣瑰姈閿曘垹顕?+闂備線娼уΛ妤呮嚐椤栫偟宓侀柟鍓х帛閻撯偓閻庡箍鍎卞ú銊╁几?AI闂備線娼уΛ妤冪矓閻㈢鍋撻崹顐ょ煉闁哄矉绠撻、姘跺幢濞嗘埈妲撮梻?- **闂佽娴烽弫鎼佸储瑜斿畷锝夊幢濞戞瑧鍙勯梺纭咁潐閸旀鎮㈤崨瀛樼厸闁逞屽墲閵囨劙骞掗崱妞惧?*闂備焦瀵х粙鎴濐焽婵夌袱ews/import_paper.py` + `pdf_import.py`闂備焦瀵х粙鎴βㄩ埀顒傜磼?  - 闂備礁鎲＄敮鐐寸箾閳ь剚绻?闂備礁鎼悧婊堝礈濞嗗骏鑰块悗闈涙啞閸犲棝鏌涢弴銊ヤ簻闁诲繒鍠撻埀顒侇問閸犳煤濮椻偓楠炴牠宕ㄦ繝鍌ゅ殼濠碘槅鍨伴幖顐ゆ暜?闂備焦鐪归崝宀€鈧碍澹嗛崚鎺楊敍濠婂嫬顎涢梺闈涚墕閹峰宕甸妶澶嬬厱闊洤顑呴崝銉╂煟椤撶喎鍔ゆい鏇樺劦瀹曠喖宕滄担渚П`build_imported_paper` 闂備礁鎼崐鐟邦熆濮椻偓璺?    `use_rules` 闂備礁鎲￠悷銉╁磹瑜版帒姹查柣鏂垮悑閺咁剟鎮橀悙鐢垫憘闁搞們鍊濋弻娑滅疀鐎ｎ亜濮﹂梺闈涙椤﹂潧鐣烽崼鏇炰紶闁告洦鍘藉В搴㈢箾?`False`闂備焦瀵х粙鎺旂矙閹烘洖鏆為梻浣侯潒閸曗晙娌紓浣诡殔閻倸鐣烽敓鐘插嵆闁绘梹浜介崑鐐寸箾閿濆懏澶勭紒璇插瀵娊鍩€椤掆偓閵?CLI 闂備胶鍘ч〃搴㈢濠靛瑤澶愬川鐎涙ɑ娅栨繝銏ｅ煐缁嬫捇鐛?  - 闂?TeleAgent闂備焦瀵х粙鎺楁偤閻氭姕mport_via_teleagent` 缂傚倷鐒﹂弻銊╊敄閸涱厾鏆ら柛鈩冪⊕婵即鏌ら幁鎺戝壐濠㈣泛顑囬々鐑芥偣閸ャ劌绲绘い?闂備礁鎽滈崑鎴﹀磹濠靛鐤?婵犵鍓濋妵婊堝磿鏉堚晜顫曢柍鍝勫暊閸嬫捇鎮介棃娑樹粯闂佸吋娼欓敃锔惧垝?    闂備焦瀵х粙鎴︽偋閸℃稑绠?done 闂佸搫顦遍崕鎰板窗濞戙埄鏁嬫俊銈呮噺閸ゅ﹥銇勮箛鎾愁仼鐞氱喖姊虹粙璺ㄧ疄闁稿氦浜懞閬嶆焼瀹ュ棙娅栨繝銏ｅ煐缁嬫捇鐛?  - 闂傚倷绶￠崑鍕囬鐐堝洦绻濆顓犲姼?AI闂備焦瀵х粙鎺撶┍濞差亝鎲?pypdf 闂備礁婀辩划顖炲礉閺嚶颁汗?+ 闂佽崵鍠愰悷銉ノ涘鍫稏?OCR + `parse_cet_text` + AI 缂傚倷鐒︾粙鎺戭潖瑜版帇鈧?
    闂佽崵鍠愰悷杈╁緤妤ｅ啯鍊?闂備浇鍋愰崢褔宕鐐插嚑闁告劏鏅滃▍鐘绘煟閹邦厼绲荤紒璁崇窔閺?*濠电姰鍨洪崕鑲╁垝閸撗勫枂闁挎梻鏅埢鏃傗偓骞垮劚閹冲酣寮插▎鎾寸厾濠靛倸顦花璇测攽椤旇娅婇柟宄板暣閹崇偤濡?*闂備焦瀵х粙鎴﹀嫉椤掑啨浜瑰ù锝堟閻棝鏌ｉ幋鐐嗘垿寮抽銏♀拺?TeleAgent闂?- **濠电偛鐡ㄩ崵搴ㄥ磹閺囩偟鏆ら幖杈剧稻鐎氭岸鏌涢弴銊ヤ簻闁诲骸顭烽弻锟犲焵椤掑啨浜归柟鍝勬娴?*闂備焦瀵х粙鎴濐焽婵夌袱ews/paper_exam.py`闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堛劌顥嬫繛鎴犳暬椤㈡瑥鈻庨幆褎鍊犲┑鐐茬摠閸ゅ酣宕愰弴鐐垫殼閹兼番鍨婚埢鏃堟煛閸愶絽浜惧┑鐘亾濞达絽婀遍埢鏃堟煛閸曨偅绂嬫繛鐓庨铻為柣妤€鐓懖鈺冪闁哄啫鍊绘す鎶芥煛閸愶絽浜惧┑?  闁诲孩顔栭崰鏍礊婵犲洤鐒垫い鎺嶇閸濆搫霉濠婂嫬鍔ゆい鈺併偢瀹曢亶顢橀悩鑼垛偓绺廵leAgent=闂佽崵濮村ú銈団偓姘煎墴瀹曡鎯旈姀銏╂祫闁荤姴娲﹁ぐ鍐綖閵堝鐓㈤柍褜鍓熼幊鐐哄Ψ鐎ｎ亶妯€闁轰礁绉瑰畷濂告偄閸涘﹤顏伴梺鍝勵槺閸庢劙宕板Δ鈧埢鎾圭疀閺囩喎顎?0 闂備礁鎲＄敮鎺懳涚€靛憡顫曟繝闈涱儏缁€鍐╃箾閸℃绠茬紒鈧埀顒勬⒑閻撳寒娈犲ù婊勭矋閹便劑鍩￠崨顓⌒曢梺鍓插亝缁诲棛鈧碍鐟╅弻銊モ槈濮楀棙顎嗙紓?  濠电姰鍨奸崺鏍偋閻樿纾?AI=闂備礁鎼悧婊堝礈濮橆兘鏀﹂柍?15 闂備礁鎲＄敮鎺懳涘Δ鍛槬婵°倕鍟€氭岸鏌涢弴銊ヤ簻闁诲骸顭烽弻銊モ槈濡厧顣洪悗瑙勬礈閸犳劙鏁嶉幇顑╃喖骞侀幒宥嗘線闂佽崵濮甸崝鎴﹀磿閹殿喖鍨濇繛鎴欏灪閸ゅ﹥銇勮箛鎾愁仼鐞氱喖鏌℃径灞藉壉闁告挻淇哄Λ銏ゆ⒑缁嬭法绠茬紒顔肩灱閼洪亶骞庨懞銉︽珫婵犮垼鍩栫粙鎾荤嵁閵忋倖鍋ら柟鐑樺灦閸ｇ儤淇婇悙鎻掆偓鍧楀箠濞戙埄鏁傞柛鏇ㄥ€ｅΔ鈧湁婵犙冪仢閳ь剚娲栭悾?  濠电儑绲藉ú锔炬崲閸愵亖鍋撻崹顐ｎ棃闁硅櫕鐩、鏃堝礋椤愬秵顨嗘穱濠囶敍濡炶浜剧€规洖娲ㄩ、鍛存⒑閹稿海鈽夋繝鈧?闂備礁鎲￠悷顖炲垂閹惰棄鏋侀柕鍫濐槸閻掑ジ鏌熼崹顐熷亾濮樿埖鐓ユ繛鎴烆焾鐎氫即鏌熼娆戠獢鐎规洘鑹鹃埢搴ㄥ箣閻愰潧鍤遍梻浣筋潐娴滀粙宕曢幘顔肩畾闁靛牆鎷嬪ù鏍煏婢舵ê鐏ｇ紒鈧崱娑欑叆婵炴垶鐟ч埊鏇熶繆椤愮姴鈧牜绮欐径鎰強闊浄绲剧紞鍡樹繆椤愩倕顣奸惇澶岀磼濡も偓椤︻垶顢氶敐鍥ㄥ枂闁告洖鐏氶弫閬嶆⒑?- **闂佽崵濮村ú锕€煤閺嵮呮殼閹艰揪绲鹃崰鍡涙煥濠靛棙顥犻柍?闂傚倷鐒︾€笛囨偡閳哄懌鈧倿宕愰悢缈犳睏闂佸湱鍎ゅ褰掑箲閸儲鐓涢柍褜鍓濋妵鎰板箳閸℃ぞ澹?*闂備焦瀵х粙鎴濐焽婵夌珜per_exam.py` + `wrongbook.py` +
  闂?`ai_notes.py`闂備焦瀵х粙鎴βㄩ埀顒傜磼閸欐ê宓嗛柡灞芥噺瀵板嫭绻濇惔鈶╂瀻闂?AI 闂備礁鎼崯顐ｆ櫠鎼淬劌鏋侀梺顒€绉寸€氬銇勯幒宥囧妽缂?AI 闂備胶鍎甸弲娑㈡偤閵娧勬殰闁圭虎鍠楅崑銊╂煟閺冨偆鐒鹃柣?Markdown 闂備胶顢婄紙浼村磿闁秴绠熼柨鐔哄У閺?  闂佽瀛╃粙鎺楁晪闂?`notes/`闂備焦瀵х粙鎴︽偋閸涱垳绠旂€光偓閸曨偆顔呴梺閫炲苯澧撮柟铏殜閹崇偤濡风€ｎ亶妲圭紒鍌氱Х椤︽潙顭胯濞尖€崇暦閵壯傛勃闁告挆鈧崑鎾活敍閻愬瓨娅栭柣蹇曞仦閸庡疇顣块梻浣告啞缁嬫垿鏁冮鍫澪ュ鑸靛姇绾偓闂佹儳娴氶崑鍛此囪閺屾稑鈻庡Ο铏逛淮濡炪倖娲戦崡鎶藉极瀹ュ洠鍋撻悷鎵暔enerated_by`=
  濠电姰鍨奸崺鏍偋閻樿纾块柟缁㈠枟閻撯偓閻庡箍鍎卞ú銊╁几?AI闂備焦瀵х粙鎴λ囬銏犵劦?
### Changed 闂?闂備礁鎲＄敮妤冩暜閻斿吋鍎婃繝闈涚墢缁€鍕煛閸曨偆绠虫俊宸灦閺岋繝鍩€椤掑嫭鐒绘繛鎴炵矌椤︾増鎱ㄩ幑顒€鎳庢牎闂佺粯鐗紞浣割潖娴犲绀嬫い鏂垮⒔椤斿懘鏌ｈ箛鎾剁缂佺粯甯￠幃浼村Ψ閳哄倹娅栭梺鍓插亝缁酣鎯岀仦绛嬬唵闁煎摜鏁告晶鐢告煕?AI闂?
- `app.py`闂備焦瀵х粙鎺戠暆閹间礁鐒垫い鎺嗗亾妞わ富鍣ｉ幊娆撳箣閿曗偓濡﹢鏌涢妷锝呭闁圭兘浜堕弻娑橆潩椤掑倸鍤紓浣诡殔椤﹂潧鐣峰Ο渚悑闁告稒婢樻晶楣冩⒑缁嬭法绠為柛鏂跨焸閹?BottomSheet闂備焦瀵х粙鎴﹀嫉椤掑嫬鏋侀柛蹇氬亹閳?**overlay 婵犵數鍋為幆宀勫窗閺嶎厽鍎戦柟娈垮枙閻掑﹪鐓崶銊︾鐎?*闂?  `Win32 GetCursorPos + ScreenToClient + GetDpiForWindow` 闂備礁鎲￠悷锕傛偋閻樺灚顫曢柛顐ｆ礀閸愨偓闂佹悶鍎洪崗姗€宕戦幘璇插強闊洦娲栫粩濂告⒑缁夊棗瀚慨鍫ユ煟?  闂佽姘﹂～澶愭儗椤斿墽绀婇柛娑樼摠閺咁剟鏌涢顒傛偧闁绘繂澧庣槐鎾诲磼濞戣京鍔搁梺鎼炲€栫划鎾崇暦濠靛惟闁靛绲肩划鎾⒑閸涘﹦鎳勯柣妤婂幘濡叉劕鈹戠€ｎ偒妫?Windows/闂備浇顫夋禍浠嬪垂閾忓湱鐭堥悗娑櫭欢鐐哄级閸偄浜悮婵嬫⒒娓氬洤浜愰柛瀣崌閺屾盯濡疯娴犙囨煟濞戞牕鍔︾€规洩缍侀弫鎰板礋椤旂厧绠戦梻鍌欑贰閸ｎ噣鎮℃径灞绢潟婵鍩栭弲顒佹叏鐟欏嫷鍎?闂備礁鎼悧婊勭椤忓牆鍌ㄩ柕鍫濇川绾剧偓銇勯弬鍨倯闂婎剦鍓熼幃妯跨疀閹惧墎顔婇梺?  闂備礁鎲￠崝鏇㈠箠閹邦喖鍨濆ù鍏兼綑缁€鍕煙椤撶喎鍧婇柛瀣尵娴狅箓鎸婃径宀婂斀闂傚倷鐒﹀妯肩矓閸洘鍋?AI闂備線娼уΛ妤冪矓閹绢喖鐭楅柛鈩冪☉閻鏌ㄥ┑鍡欑妤犵偑鍨荤槐鎾诲醇閻斿壊娼￠梺骞屼礁瀚欢鐐哄级閸偄浜悮婵嬫煟韫囨挾绠扮紒缁樺浮閹即濡烽埡浣侯槰闂佸憡渚楅崰鏍暱闂傚倷鐒︾€笛囨偡鏉堚晜顫?0 缂傚倷绀侀ˇ鎵暜濡も偓铻為柕鍫濐槸缁犺偐鈧箍鍎辩€氼喚绮欐繝鍥ㄧ厾濠靛倸顦花璇测攽椤旇娅婄€规洘顨婇獮搴ㄦ嚍閵夘垳宸濋梻?  闂備焦瀵х粙鎴︽偋閸℃稑绀勯柨娑樺閸嬫捇宕烽鐐版勃缂?Flet 1.0.5 `page.overlay` + `Container(left/top)` 缂傚倸鍊烽悞锔炬崲閸岀儐鏁嬫い鏃堟暜閸嬫挾鎲撮崟顓犲彎缂傚倸绉撮幊姗€骞冩禒瀣亜闁告稑锕ラ悵锟犳⒑闂堟稒顥滈柛瀣功濡?
### Added 闂?闂備礁鎼悮顐﹀磿閹绢喗鍎婃繝闈涱儐閺咁剟鏌涢锝囩闁告柨鎳庨埥澶愬籍閸屾埃鏋呴梺闈涙椤﹁京鍒掗銏╂晢闁逞屽墮鐓ら柟鐐灱閺嬫梻鐥弶娆炬Ш缂佲偓? 闂佽崵濮村ú銈囩矓鐎垫瓕濮抽弶鍫氭杹閸嬫捇鎮介棃娑樹粯闂?
- **闂備礁鎲￠崝鏇㈠箠閹扮増鍋柛鈩冪☉閻愬﹥绻涢幋鐏活亣銇愮€ｎ剛纾奸柣娆愮懃濡稑危閵堝绠?*闂備焦瀵х粙鎴︽偋婵犲洤钃?`cetapp/vocab.py` + `assets/vocab/*.csv`闂備焦瀵х粙鎴βㄩ埀顒傜磼?  CET4 1842 闂?/ CET6 1350 闂佽崵濮村ú銈囩矙閸曨厽顫曟繛鍡樻尭鐟欙附銇勯幇璺侯洭闁告瑩绠栭弻?闂佽崵濮村ú銈囩矓閻㈢鐒?闂傚倷鐒﹁ぐ鍐晝閿濆洨涓?闂佽崵濮村ú銈囩矓閻㈠憡鍋嬮悗闈涙啞鐎氭氨鈧箍鍎卞ú銊у?濠电偞鍨堕幐鎼佲€﹂悜濮愨偓?濠碘槅鍋嗘晶妤呭垂鐟欏嫷娈介柛銉墯閺咁剙顭块懜鐢点€掔紒鈧?  闂備胶顭堢换鍫ュ礉鎼淬劉鈧牠宕堕埡鍐╋紡闂佸憡鐗槐鏇㈢嵁椤彃V 濠?sjzu-cet-express 闂備胶鎳撻悘鍫ュ磻閹剧粯鐓犻悗鍦У椤ュ鏌熼鑺ュ碍闁崇懓鍟撮獮鍥煘閹傚?- **闂備礁鎼悮顐﹀磿閹绢喗鍎婃繝闈涱儏缁€鍡涙煕閳╁喛渚涢柛?*闂備焦瀵х粙鎴︽偋婵犲洤钃?`views/dictionary.py`闂備焦瀵х粙鎴︽嚐椤栫儐鏁嗛柣鏂挎憸閳绘洟鏌ｅΟ鑽ゆ菇闁逞屽墮椤﹂潧顕ｉ鍕骇婵炲棛鍋撳鏃堟⒑闂堟稒顥滈柡鍫墴閹繝鏁嶉崟顒€鐝伴悗骞垮劚閸熺娀宕戦幘鎰佸悑闊洦娲滈ˇ顐︽⒑?  闂備礁鎲￠幐鍝ョ矓閸撲焦顫曢柟杈鹃檮閸ゅ倿鏌￠崘锝呬壕闂佺绻愰崐鍧楃嵁閺嵮岀叆闁告侗鍘兼禍?闂?闂佽崵濮村ú銈囩矓闂堟侗鐒芥い鏍仜绾偓闂佸疇妫勯幊鎰矆閸曨倠娑㈡偋閸繄浠兼俊?缂傚倷鑳剁€氬繘宕橀妸褍濮搁柣搴＄仛婵姤鎱ㄩ妶澶嬪亯闁挎繂顦繚婵炴挻鍩冮崑鎾绘煕閿濆懐鎽犵紒瀣攻瀵板嫰宕煎顑垮婵炶揪绲块弲顐⑽ｉ妶澶嬬厸鐎广儱鎳愰悾顓㈡煃瑜滈崗娑橆渻閹烘柡鍋撻棃娑欐拱闁挎稒鍔曢～婊堝醇閵忋埄妲撮梻?闂備礁鎲″缁樻叏閹绢喖鐭楅柛鈩冪☉绾偓闂佸搫娴勭槐鏇炍ｉ妶澶嬬厸闁割偒鍋勬晶鍓х磼?  闂備線娼уΛ妤呮偤閹?濠电偞鎸婚懝楣冾敄閸涜埇浜归柣鎰嚟閳绘棃骞栧ǎ顒€鐏柣鎴畵閺岋綁濮€閵忕姵鐏嗛梺浼欓檮缁诲牊淇婇弶鎴悑闊洦娲滈ˇ鈺呮⒑?`ai_agent.word_details`闂備焦瀵х粙鎴炵附閺冨牊鍤堥柟杈鹃檮閸ゆ劙鏌涘▎鎰电劷濞村吋鍔欓弻?婵犵數鍋炶ぐ鍐╂櫠娴犲鏋侀柟鎹愬煐鐎氭氨鈧箍鍎卞Λ娆撍夐幋锔界叆婵炴垶锕╁褏绱?  AI 闂備礁鎼悧婊勭椤忓牆鍌ㄩ柕鍫濇川绾剧偓銇勯弮鍥撴い蟻鍥ㄧ厵缂佸顑欏Ο鈧梺鍦焾绾绢厾妲愰弮鍫晩闁告瑣鍎崇粈鍌毼旈悩闈涗哗婵炲绋撳Σ鎰板煛閸愶絽浜惧ù锝呭暙椤ュ秵銇勯弮鈧ú婊呮閺冨牜鏁婇悶娑掆偓鍏呭?- **闂佽崵濮村ú銈囩矓鐎垫瓕濮抽弶鍫氭杹閸嬫捇鎮介棃娑樹粯闂?*闂備焦瀵х粙鎴︽偋閸℃鏆﹂柣鏃傚劋鐎氭氨鈧箍鍎卞Λ娆撳箯閸楃儐娓婚柕鍫濇搐娴狀垶鏌嶈閸撴瑩鎯屾笟鈧幆浣糕攽閸ャ劌鍔呴梺鍦亾閸撴岸宕甸妶澶嬬厱闁瑰鍋橀懜顏堟煃瑜滈崜娆戠矓閻ゎ垬浜圭€广儱顦涵鈧梺鍝勬祩娴滅偟绮堥崱娑欑叆婵炴垶鐟ㄦ竟妯汇亜閺囶澀鎲剧€规洘鐟╅幃婊兾熸笟顖涙闂備礁鎼悧鍡浰囬姣椽骞橀崜浣癸紡?闂備胶顭堝ù姘跺储閻愵剦娈介柛銉墮绾偓闂佸搫娴勭槐鏇炍?  闂?842/1350闂備焦瀵х粙鎴λ囬銏犵劦妞ゆ垼娉曢ˇ锔界箾閸欏灏甸柣銉海椤﹀綊鏌ｅ┑鎰灍闁挎稒鍔欓獮瀣晲閸ャ剱?1500闂備線娼уΛ鏃傜矆娓氣偓瀹曪絽顫濇潏鈺傦紡閻熸粍妫冮幃鐢割敊閺傘倗鐭楅梺纭呮彧缁插灝危?1500闂備焦瀵х粙鎴︽偋閹剧粯鍋熸い鏃€鏋荤槐锝夋煙鐎涙鐭岄柛鐘筹耿閺屾稖绠涢幘璺侯暫閻熸粍婢樺ú銊╁箹?1500闂?  闂備胶顭堝ù姘跺储閻愵剦娈介柛銉墮缁€鍌炴煏婵炵偓娅呮繛?1350闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堚晜绌縏F-8-BOM CSV 闂?`<闂備浇妗ㄩ懗鑸垫櫠濡も偓閻ｅ灚绗熼埀顒勫箚閸曨垼鏁婇柤娴嬫櫇鍗?/exports/`闂備焦瀵х粙鎴︽嚐椤栫儐鏁嬮梺顒€绉寸粈鍕煕濠靛棗顏柛濠勬暬閺屻倖绺芥径澶岀泿婵犳鍠掗弲鐘荤嵁瀹ュ绠荤€规洖娲ㄩ敍娑㈡⒑?
### Fixed

- Flet 1.0.5 闂備胶顭堢换鎺楀储瑜旈、娆撳箛閻楀牊娅栧┑顔界箖閻″朝pupMenuItem` 闂傚倸鍊稿ú鐘诲磻閹剧粯鐓?`content=`闂備焦瀵х粙鎴︽偋閸涱垳绠斿鑸靛姇缂佲晜銇勯弽銊р槈闁?`child`/`text`闂備焦瀵х粙鎴λ囬銏犵劦?
## [1.3.0] - 2026-12-08

### Added 闂?闂佽崵濮崇粈浣规櫠娴犲鍋柛鈩冪懃鐎垫煡鏌ゆ慨鎰偓妤呭春?/ 闂備焦鎮堕崕鎶藉磻閻愬搫鏋侀柛锔诲幘閸?/ PDF 闂佽娴烽弫鎼佸储瑜斿畷?/ 闂備礁鍚嬪Σ鎺楋綖婢舵劖鍊跺璺侯儛濡插綊骞栧ǎ顒€濡兼繛鍛灲閹鎷呴悷鎵槰濡炪倖鎸婚幃鍌炲极瀹ュ閱囨繝闈涙－濞碱剟姊洪悡搴″笭缂侇喗鐟ラ湁闁稿瞼鍋涚粈鍡涙煟濡寧鐝柡鍡╁弮閺?
- **闂佽崵濮抽悞锕€鐣峰鈧、姗€宕妷銉ヮ嚙闂佺厧顫曢崐妤呭春閻樼粯鈷戦柟缁樺笧鏍￠梺璇插瘨閸ㄥ爼寮澶婃嵍闁圭厧娼甽e 缂傚倷鑳舵慨顓㈠磻閹惧墎纾奸柟鎯ф噽閻ｅ灚銇勯妷锔藉磳闁?*闂備焦瀵х粙鎺楁偤閻氱撤eme.py` 闂傚倷鐒﹁ぐ鍐矓閹绢喖鐤柟鎯ь嚟閳绘棃鏌熼鐔峰潑闁稿鎸炬禒锕傛倷椤戝彞鎴峰┑鐐差嚟婵即宕愬Δ浣规珷婵犻潧顑呰繚閻庡箍鍎卞Λ娑欑閹间焦鐓?闂備胶鍋ㄩ崕鏌ュ蓟閿熺姴鐒?  濠电偛顕慨浼村磹濡や焦娅犳繝闈涙处娴溿倝鏌熼柇锕€鐏遍柡鈧禒瀣厸闁告劦鍘界涵鍓ф喐閻楀牏鍙€妤犵偞鍨块敐鐐侯敊閸撗屾Х`apply()` 闂備胶顢婂▔娑㈡晝閵夆晛钃熷┑鐘叉处閸ゅ矂鏌涘▎蹇ｆЧ缂佽埖鐓￠弻娑橆潩椤掍焦鎷卞銈嗗笧閸嬨倕鐣峰Ο琛℃瀻闊洦姊婚ˇ銉╂⒑閸︻収鏆柛瀣崌閺岋繝宕煎┑鎰﹂梺鍛婂煀缁绘繂鐣峰┑瀣亹闁绘垶顭囬妶浼存煟閻斿摜鎳冩俊顐ｎ殔闇夋俊顖欑秿閻旂厧鐏抽柧蹇ｅ亜娴犳挳姊?  闂備胶鎳撶粻宥夊垂婵傜纾婚柛鈩冪☉绾偓闂佹儳娴氶崑鍛此囪閺岋綁濮€閵忕姵鐎鹃梺鍝勬噷閸庡灚淇婄€涙ɑ濯撮悷娆忓妤犲繘姊婚崒姘闁稿鎹囧娲箵閹烘枬銏ゆ煙椤栨岸鍙勫┑鈩冩尦瀹曟帒鈽夊銉ヤ壕闂?婵犵數鍎戠紞鈧紒顔惧亾缁旂喐绻濋崶褏鐓戦柣蹇曞仩婢瑰牓宕㈤鍕厵妞ゆ埈鍓欏Λ妤吽夎箛娑欑厸?闂?6 缂傚倸鍊风粈浣衡偓姘煎墮椤斿繑娼忛埡鍌氼仼闂佸憡鍔﹂崢濂杆夎箛娑欑叆?  缂傚倷鑳堕搹搴ㄥ垂閸偆鐝跺┑鐘叉处椤?+ hairline 闂備礁鎲＄敮鎺懳涘Δ浣虹彾?+ iOS 缂傚倷绶￠崹闈涚暦閻㈤潧鍨濇繛宸簼閸ゅ矂鏌ょ喊鍗炲闁伙綁浜堕弻锟犲磼濞戞﹩妫嗙紓渚囧枛缁夌數绮嬮幒鏃€宕夊〒姘煎灡閳诲酣鏌ｉ悢鍝ユ噧闁稿锕﹀Σ鎰枎閹惧磭顔囨繝銏ｅ煐閸旀牜浜?闂佽绨肩徊缁樼珶閸儱鏄?闂備礁鎲￠〃鎰閺囩喐娅?
  闂備礁鎲＄敮鎺懳涘▎鎿冩晩鐎光偓閸曨偆顔婇悷婊冭嫰閳诲酣濮€閵堝懐顦ч梺闈浥堥弲娑㈠礉閵夆晜鈷戦柟缁樺笧鑲栫紓渚囧櫘閸ㄥ爼寮鍡楃窞婵炴垶姘ㄩˇ顔剧磽娴ｇ懓濮堟い銊ユ嚀閵囨劕鈽夐姀鐘插敤闂佹悶鍎洪崜锕傚汲椤栫偞鐓涚€广儱鎳愮粻铏圭磼閹板墎绡€婵﹥宕樼粻娑㈠籍閳ь剟锝為弽顓熺厸闁糕剝菧娴犵娀鏌?- **闂佽崵濮崇粈浣规櫠娴犲鍋柛鈩冪懃鐎垫煡鏌ゆ慨鎰偓妤呭春閻樼粯鐓ユ繛鎴烆焽婢ф盯鏌＄仦鏂ゆ敾闁靛洤瀚伴幃浠嬪川婵犲啨鈧啴姊?*闂備焦瀵х粙鎺楁嚌妤ｅ叝鍥嚒閵堝棗鏋傞梺绋挎湰娑撹鎷呴崜鎻掓闂婎偄娲㈤崕宕囩矆閸曨剛绠鹃柡澶嬪灦閸も偓婵?婵犵數鍎戠紞鈧紒顔惧亾缁旂喐绻濋崶銊︽珫婵犮垼娉涢悧鍐磻閹惧瓨濯寸紒瀣硶缁犳帡鏌ｉ悩宸剰闁哥喕娅曠粩鐔哥節閸ャ劍娅栭梺鍓插亾缁蹭粙顢旈幖浣圭厸閻庯綆鍋嗛惌搴ㄦ煙?闂?
  闂?缂?婵?闂備焦妞块崢濂稿疮閸ф鐒婚柣鎴ｅГ閺咁剙顭跨捄铏瑰闁稿鎸婚幏鍛村传閵夛附鍠曞┑鐐舵彧缁查箖骞愮拠鍙傛稑鐣濋崟顐嬨儱霉閿濆浂鐒剧€殿喖娼￠幃姗€鎮欓埡浣峰闂佽瀛╃粙鎺椼€冮崨鑸汗闁秆勵殕閺咁剟鏌涢鐘茬仾鐟滅増鐩弻?闂備礁鎼粔鏉懨洪妶澶婇棷?濠?闂備胶绮〃鍫ュ箠閹捐桅闁搞儺鍓氶弲顒傗偓鍏夊亾闁告洏鍔屾禍鐐叏濡櫣锛嶇紒鐘崇墵閹?  Text/TextField/Dropdown 闂備焦鐪归崝宀€鈧凹鍨辩粋宥夊Χ婢跺鍘掗棅顐㈡处濮婂鍩€椤掑鐏﹂柡灞芥嚇閹晠寮界粙娆炬Ч缂佸顦伴幏鍛村传閵夛附绶伴梻浣虹帛缁本鎯斿鍛潟婵娉涜繚婵炴挻鍩冮崑鎾寸箾闂傛潙宓嗙€殿喖鐖煎畷褰掝敊閼测晝鐣抽梺纭呭閹活亞鎷嬮敐鍥潟?  闂備焦鎮堕崕鎶藉磻閻愬搫鏋侀柛锔诲幘閸楁碍绻涢崱妤冪缁炬儳顭烽弻娑滅疀閺囥劌濮曠紓浣戒含濞夘湉 闂佽崵濮崇粈浣规櫠娴犲鍋柛鈩冪☉缁€鍌炴煏婢跺牆鍔氱紓宥嗘崌閺屻劌鈽夊▎鎴斿闂佸搫妫涢崰鏍嵁閹达富鏁婇柣鎰靛墰閻涖儵鎮峰鍛暭婵炲弶绮岀叅闁圭瀛╃紞鍥煙閹勫櫧妤犵偑鍨介弻娑滅疀閹惧啿绗紓渚囩厛閸撴氨绮欐径瀣劅闁靛瀵岄崥鍛磽娴ｅ壊妲锋繛鏉戞喘椤㈡岸鍩￠崨顓炲挤闁圭厧鐡ㄧ粙鍫ュ磻閹捐纾兼慨姗嗗墮娴煎酣姊?  闂備胶顭堥鍛崲閹版澘围闁兼亽鍎抽埞宥嗙節闂堟稒顥犻柟鐣屽█閺屾盯鏁傞崫鍕瀴濠电姭鍋撳ù鍏兼綑閹?user_data.json闂?- **闂備焦鎮堕崕鎶藉磻閻愬搫鏋侀柛锔诲幘閸?*闂備焦瀵х粙鎺戠暆閹间礁鏋佸┑鐘插枦缁?/ 闂備礁鎲￠〃鍡椕哄┑瀣剨?/ 闂佽娴烽弫鎼佸储瑜斿畷锝夊幢濞嗘劕鐝伴梺鍝勬川閸嬫稓绮?/ 闂佽瀛╅崘鑽ょ磽濮樺崬濮柛鏇ㄥ灠缁狀噣鏌曟径鍫濆姕闁哥喓鍋ら弻锝夊Ω閵夈儺浠奸梺鎼炲妼缂嶅﹤顫忔禒瀣ч柛鈩兩戝В澶嬬箾閹寸偞灏柟纰卞亰瀹曞綊妫冨☉杈ㄦ〃闂侀潧顦崕閬嶆倶閳哄懏鈷?闂備胶鍋ㄩ崕鏌ュ蓟閿熺姴鐒?  闂備礁鎼¨鈧紒杈ㄦ礀鐓ら柣妤€鐗婃禍銈嗙箾閹寸伝顏勵嚕?`recycle_bin.json`闂備焦瀵х粙鎴︽偋閹扮増鍎婃い鏍仜绾偓闂備礁鐏濋鍡涙倵椤旀祹褰掓偐閻戞銆愰柣銏╁灱閸嬪﹤鐣烽柨瀣剁矗濞达綀娅ｉ鏃堟⒑娴兼瑧绋婚柣鐔村€楅崚鎺撴償閵忋埄娴勯柟鑲╄ˉ閳ь剙纾禒姘舵煟閻愬鈼ら柛鏃€鍨甸埢鎾绘晲婢跺鐧勯棅顐㈡储閸庢娊鐛姀銈嗙厵闂婎剚褰冮崝姘舵煙鐠囇呯瘈鐎殿噮鍓熷畷鍫曟晜缁涘浠?  缂傚倷绀侀ˇ鎶筋敋瑜斿畷?`recycle_notes/`闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堛劎绠橀柟宄邦儔瀹曟粏顦撮柡瀣€搁—鍐Χ婢跺閿悷婊呭閻擄繝寮婚崨鏉戠疀妞ゆ挾鍠曢幏顐︽⒑鐠団€冲箲闁搞劌缍婅棟闁哄被鍎辫繚婵炶揪缍侀弲鎻掝潩閿曞倸绠归悗娑櫳戠粈鈧梺鎼炲妼缂嶅﹤顫忔禒瀣ч柛鈩冾殘娴犳劖绻涢幋鐐村皑闁稿鎹囧鍝勨枎閹勭亶缂備焦妫佸畷鐢靛垝濮樿埖鍋栭悗鐢殿焾閼?  闁荤喐绮嶆刊浠嬵敋瑜忛懞閬嶅箮閽樺顦梺缁橆焽缁垶鎮甸悢鍏肩厸闁告劦鍘奸悡鎰熆瑜忔繛鈧柟顔ㄥ洤鐓涢柛鎰ㄦ櫅閳ь剛鍋ら弻娑㈠箳閺傚簱鏋呭┑鐐叉噹闁帮絽顕ｉ鍕倞闁挎梻鐡旈崑銊╂⒑闂堟稒顥滈柛濠佺矙椤㈡瑩寮撮悩鐢碉紴濡炪倖姊瑰Σ鎺楀储椤掑嫭鐓曢煫鍥ㄦ煥閳绘洘淇婇锝嗗唉鐎规洖鐖奸幃娆戔偓娑櫳戝В鍡欑磽娴ｈ鈷愰柣鐔村劚閻ｇ敻宕卞☉妯煎€為梺缁樺姈瑜板啴鎮?v1.2.x 闂備胶鍎甸弲娑㈡偤閵娧勬殰闁圭虎鍠栫粈鍡涙煟濡偐甯涢柣?  闂佽崵鍋炵粙鎴炵附閺冨倹瀚婚柣鏃傚帶杩?- **PDF 闂佽娴烽弫鎼佸储瑜斿畷鐢割敇閵忊剝娅栭梺鍓插亖閸庤尙绮婇埡鍛厾閺夊牄鍔嶉埛鎺旂磽瀹ュ拋妯€闁?*闂備焦瀵х粙鎺戠暆閹间礁鏋佸┑鐘插枦缁憋絾淇婇婊呭笡闁圭兘浜堕弻銊モ槈濡厧顣洪梺璇″灠閻楀﹪鏁嶉幇顑╃喖宕楅懖鈺冨炊/闂傚倷绶￠崑鍕囬悽绋课?缂傚倷鐒︾粙鎺戭潖瑜版帇鈧礁顓奸崶锝呬壕闂傚牊绋掔拹锟犳煕?闂佽崵鍠愰悷杈╁緤妤ｅ啯鍊靛ù鐘差儐閺咁剙顭跨捄铏瑰闁稿鎸婚幏鍛矙鐠侯煈妲归梺鑽ゅТ濞层倗绮旈棃娑宠€?  闂備焦瀵х粙鎴︽偋閹扮増鍎婃繝闈涱儏缁狙囨煃閵夈儱鏆辨鐐灲閺屻劌鈽夊鍡樞ら梺閫炲苯鍘哥紒鈧笟鈧、妤呮偄閸濄儮鏋欓梺缁樏崯鑳暱闂備礁鎲＄粙鎴︹€﹂鐘愁潟婵甯╮kdown 闂佸搫顦遍崕鎰板礈濮樿鲸鏆滈柟鍓х帛閺咁剚鎱ㄥ鍡楀箻闁搞劎鍘ц灋?闂佽崵鍋炵粙蹇涘礉瀹ュ鍋?闂備礁鎲＄敮妤呫€冩径鎰?闁诲孩顔栭崰妤€煤濠婂牆鏋侀柕鍫濐槹閺咁剙顭跨捄渚Ш闁荤喎绻掔槐鎺楊敃閵堝洤绗″┑鐘亾濞村吋娼欓幑?  闂佽娴烽弫鎼佸储瑜斿畷鐢割敇閵忊剝娅栧┑鐐差槷闊惥ortlab + Windows 缂傚倷绶￠崹闈涚暦閻㈤潧鍨濋柣鎴烆焽閳绘梹銇勯幘璺烘瀾闁诲寒鍣ｉ幃妤€鈽夊▎宥勬勃缂傚倸绉撮澶婄暦濮椻偓瀹曘劑顢橀悩顔间户闂備焦瀵х粙鎴︽儗娴ｇ儤顐芥い鎾卞灩缁€鍕煕濠靛棗顏╅柣?`exports/` 婵°倗濮烽崑鐐哄磿婵傜鍚规繝濠傜墕缁€?  闂備胶鎳撻悘姘跺箰閸濄儲顫曢柟杈剧畱杩?- **闂佽绨肩徊缁樼珶閸儱鏄ラ柛娑欐綑鐟欙箓鏌涢锝囩畾閻?*闂備焦瀵х粙鎺楁嚌妤ｅ啫鏄ユ繛鎴炵懕缁?+ 闂備礁鎲￠〃鍡椕哄┑瀣剨?+ 闂傚倷鐒︾€笛囨偡閳哄懌鈧?闂?闂備線娼уΛ妤呮嚐椤栫儐鏁嗛柣鏂挎憸閳绘洟鏌ｅ鍡楁灀闁稿鎸搁鑹扮疀閺囩媭妲眎OS 闂備礁鎲＄敮鎺懳涘▎鎿冩晩鐎光偓閸曨偆顔婇悷婊冭嫰閳诲酣濮€閵堝懐顦梺鎼炲劘閸斿本鎯旀繝鍥ㄧ叆婵炴垶锚椤ㄦ瑧绱掑鎹愬厡闁圭懓瀚伴、娑橆煥閸曨剚顔?  闂備胶绮幐鍡涘礃椤忓嫮鍘梻浣哄劦閺呮繈藟閹版澘绠垫い蹇撶墛閺咁剙顭块懜鐢点€掓鐐灲閺岀喖鐓幓鎺戝闂?+ 闂備胶鎳撻悺銊╁礉濡ゅ懎浼?闂?闂備線娼уΛ妤呭嫉椤掍焦鍙忛柕鍫濐槸瀹告繂鈹戦悙鑼皑闁稿鎸搁鑹扮疀閺囩偠鈧潡姊虹紒妯兼噽闁告挻鐩幃?AI 闂備胶顭堢换鍫ュ磿鏉堫偁浜规繛鎴欏灮瀹撲線鎮归崫鍕儓鐎殿喗濞婇弻鏇㈠幢濡ゅ啰鍔銈嗘⒐濞叉粎妲愰弮鍫晩閻炴稈鈧厖澹曢悗骞垮劚閸熺娀宕戦幘璇茬＜闁绘劦浜栭崑鎾寸節閸パ冨敤?  濠?8 濠碉紕鍋戦崐娑綖婢舵劕鏋佺憸鐗堝笒閺嬩焦绻涢幋鐑嗘畽缂佲偓?5 濠碉紕鍋戦崐鏇犵不瀹ュ鐒垫い鎺嗗亾闁稿﹦鎳撹灋妞ゆ劑鍊栧畷澶嬨亜閺嶃劎鐭嬮柡鍡欏█閺屾稖绠涚€ｎ亜顫囬梺绋块閻°劎绮氶崡鐐╂斀闁割偆鍠愰悾顒勬⒑缁嬭法绠抽柛妯犲浂鏁婇柟鎵閺咁剟鏌涢鐘插姶婵炲瓨娲栭—鍐Χ婢跺閿梺鍦劦閺呯娀鐛幋婵堟殝闁哄鐏濋懓鍧楁⒑闂堟稒顥欑紒鈧笟鈧棟濠电姵纰嶉悞楣冩煏婵炲灝濡块柛搴㈢叀瀵爼鎮滈崱妤€骞愮紓浣诡殔椤﹂潧鐣烽敐鍛傛棃鍩€椤掍胶闄勯柡宥庡幖娴肩姷鈧箍鍎辩换鎺旂矆閸℃稒鐓?
### Compatibility

- 闂備礁婀遍。浠嬪磻閹剧粯鐓涢柛顐ｇ箥濡茶淇婇顐喊鐎规洘绻堥幃銏㈡嫚閹绘帒绠ｉ梻浣瑰缁嬫垿鎮ф繝鍛殲闂?闂備礁鎲＄敮鐐哄礂濮椻偓閵?缂傚倷绶￠崰妤呭磿閹惰棄绠?闂佽娴烽弫鎼佸储瑜斿畷锝夊幢濡ゅ﹥绂?闂佽崵濮村ú銈団偓姘煎墴瀹曡鎯旈埥鍡樼?闂備胶顢婄紙浼村磿闁秴绠熼柍銉﹀墯濞?闂傚倷鐒︾€笛囨偡閳哄懌鈧倹绂掔€ｎ偆鍘掗悗骞垮劚閹冲秶鍒?AI 闂備礁鎲＄敮妤冩暜閻斿吋鍎婃繝闈涱儐閺咁剙顭跨捄鍝勭槰闁衡偓閽樺妲?  濠电儑绲藉ú锔炬崲閸愵亖鍋撻崹顐ｂ拹缂佸顦濂稿川椤撶姷袦闂備焦瀵х粙鎺楁儗閺夋獌per_questions`闂備線娼уΛ鏃傛媼椤ょ皡re API 濠电偞鍨堕幐鍝モ偓娑掓櫅铻為柨鏇炲€哥€氬顭跨捄渚剱婵炲牆鐖奸弻鐔烘嫚閳ヨ櫕鐏嶉梺缁橆殘椤牓顢氶敐鍫㈢杸闁规崘鍩栧▓顕€姊虹粙璺ㄧ疄闁告柨鐭傚畷銉р偓锝庡厴閸嬫捇鎮烽幍顔炬殯闂?
## [1.2.6] - 2026-12-08

### Changed 闂?闂備礁鎲￠崙褰掑礈濞嗘劖鍙忛煫鍥ㄦ礃鐎氭岸鏌涢埄鍐炬當闁绘帟鍋愰幉鎼佸箯瀹€濠傛缂備降鍔嶆繛濠傜暦閵忋倕鍙婇煫鍥ф捣閻帞绱撻崒姘殲闁糕晛锕﹀Σ鎰枎閹惧疇鍩炲銈嗙墬閻熝囶敂闁秵鐓曢柟閭﹀墯閸ｄ粙鏌ｉ妶鍛棞閾伙綁鏌嶉妷銉э紞闁逞屽墰閸忔﹢寮鍥︽勃闁告瑣鍎遍崹婵囩節?闁诲孩顔栭崰鎺楀磻閹惧墎纾奸柣妯诲絻閼稿湱鈧鎸稿Λ婵嬪箖?闂?
- **闂備礁鎲＄敮鐐寸箾閳ь剚绻涢崨顓㈠弰鐎规洘顨婃俊鎼佸煛娴ｇ袚婵犵妲呴崹顏堝焵椤掆偓绾绢參鍩€椤掑嫭鏁辩紒瀣槺閳ь剨缍嗛崢鐣岀矈閺夋５褰掓偑閸涱垱鍋ч梺?*闂備焦瀵х粙鎺楁偤閻氱棤stening_media.py` 濠电偞鍨堕幐鍝ョ矓閹绢喖鐤柍褜鍓熼弻娑㈠冀瑜庨崳褰掓煙椤栨氨澧涚紒鍌涘笧閹峰鐣烽崶鈹厾绱撻崒姘殲闁搞劌婀遍崚鎺楀礈娴ｇ懓纾銈嗙墬濮樸劎绮?  闂備焦瀵х粙鎴濐熆閸炴樄lib 濠电偞鍨堕幐鎼侇敄閸緷?闂傚倷鐒﹁ぐ鍐矓閻戣姤鍎?hf-mirror 缂傚倷鐒﹀Λ蹇涘垂閹惰棄纾婚柨婵嗩槸閺嬩胶绱撻崼銏犘ョ紒澶庡亹缁辨帗寰勬繝搴ｅ悑濠电偛鎳庨柊锝夊极瀹ュ懐鏆嗛柍褜鍓涢埀?75 闂佽崵鍋炵粙鎴︽儗婢跺本顫曟慨妯挎硾杩濋梺绋挎湰缁诲嫬危閺囥垺鐓曢柟鐑樼箓娴滄繈鎳氶埡鍛厱闁靛鍎洪崕蹇曟喐閹跺﹤娲ょ€?  faster-whisper-base.en 濠电偞鍨堕幐鎾磻閹炬枼妲堥柟鍨暕閹秶绱掓潏銊х疄婵﹥宕樼粻娑㈠箻閼稿灚顓鹃梺鑽ゅ枍缁€渚€骞婃惔锝傚亾閸偓鑰跨€规洘锕㈠畷銊╊敍濠婂嫮鈧參姊洪幐搴ｂ槈婵犫偓閻ユup 闂佽崵鍠嶇粈渚€骞婃惔銊ョ煑?`{app}\models\`闂?  dist 闂備胶顭堢换鎰矓閹绢喗鍋╅柕濞у嫬鏅抽梺鍛婁緱閸ㄤ即銆傛總鍛婄厱婵﹩鍓涢悘杈ㄧ箾閸欏顎滈柕鍥ㄥ姍瀵挳鍨鹃搹顐敹闂?`models\`闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堫偂鍚柟鍙夋尦閺佹劙宕卞▎灞戒壕闁兼亽鍎禍婊堟煕濠靛棗顏痪?= 闂備礁鎼悧婊堝礈濮橆兘鏀﹂柍褜鍓涚槐鎾诲磼濞戞瑥纰嶉梺?闂?闂備礁鎲￠崝鏇㈠箠閹扮増鍋柛鈩冪☉缁€鍫熴亜閺嶃劎鈯曢柟鐑戒憾閺?  濠电偞鍨堕幐鍫曞磹濞戙垹鐒垫い鎺嗗亾闁硅櫕鍔曢埢鎾诲即閻樼數锛濋梺鎯х箺椤鐥鐐寸厵闁诡厽甯掗崝婊冣攽椤斿搫鈧繈寮婚妸銉㈡瀻闁归偊鍓涢崐鎺旂磽娴ｆ彃浜惧┑鐐叉▕娴滄粌鈻嶉姀銈嗗仭濞达絽鎲￠崳鎶芥煃瑜滈崜姘跺蓟閿熺姴鐒?*濠电偛顕慨楣冾敊婵犲嫮绀婄€广儱顦粻姘舵煕濞戝崬骞栭柡瀣嫰閳藉骞橀幇浣稿壎闂佺绻戣摫缂佸顦濂稿川椤撯槅鍞归梻浣哄帶閻ゅ洤螞閸曨喓浜归柛灞剧矋鐏忓酣姊洪崹顕呭剰闁诲繑顨堥埀顒侇問閸犳岸骞婇幘璇插惞妞ゆ挾鍠撻埢鏃堟倵閿濆骸骞楃紒?*闂?- **缂傚倷绀侀ˇ顖炩€﹀畡鎵虫瀺?small.en 闂備礁鎲￠悷顖炲垂閸洖鐒垫い鎺嗗亾妞わ附濯介崯顖炴⒑?*闂備焦瀵х粙鎺楁嚌閹屽晠濠电姵鑹鹃惌妤呮煠婵傚壊鏉洪柛鐔锋捣缁辨捇宕橀幆褎鐝濋梺闈╃到閸㈡煡鍩㈤幘鍨涘亾閿濆骸澧繛鍫濈焸閺?small.en 闂備胶鍘ч〃搴㈢濠婂嫭鍙忛柍鍝勬噹閻愬﹪鏌ｉ幇顖樷偓鈧柛瀣崌閸┾偓妞ゆ帊鑳堕埢?  base.en闂備焦瀵х粙鎺旂矙閹烘洖鏆為梻浣规偠閸斿矂顢栭崟顓犵當闁告稒娼欑粻顖氼熆鐠轰警妲洪柣顓炵焸閺?base.en闂備焦瀵х粙鎴︽偋閸℃稑鑸归悗闈涙憸绾剧偓銇勯弴鐐搭棤缂佲偓閸℃稒鐓忛柛鈩冾殔閳ь剙鐖奸崺鈧い鎺嗗亾闁兼椿鍨冲Σ鎰板箣閻愭潙寮块柣搴秵娴滄粓鎮楁繝姘厸閻庯綆鍋勬慨鍌炴煃瑜滈崜娆戠矓瀹曞洨绠斿鑸靛姇缁€鍐偓骞垮劚閹冲骸袙婢舵劖鐓熸繝濠傜墱閺嗘帞绱掑Δ鈧幊蹇擃焽椤忓牊鍋╅悘鐐电《閸嬫挸螣閸忕厧顎涢梺闈涚墕濡參寮ㄩ柆宥嗙厪?- **闂備胶顭堢换鎺楀储瑜旈、娆撳箛閺夎法鐫勯悷婊冪箳濡叉劙鏁傞柨顖氫壕婵炴垶顏伴幋锔藉亯闁挎繂娲︽刊?*闂備焦瀵х粙鎺斿枈瀹ュ憘娑㈩敇閵忕姴鐝橀梺缁樻⒒閳峰牓寮抽弴鐘电＝闁告劖鍎抽弸銈囩磼閹插顩柍褜鍓氱粙鎺楁晪闂佸摜鍠愰幑鍥х暦濡ゅ懎唯鐟滃酣鎮?`{"model_bin": ...}` 闂備礁鎼粔鏉懨洪埡鍜佹晩闁搞儺鍓氶悡鍌溾偓骞垮劚濡瑩鎮￠埀?  闂佽崵鍠愰悷銉ノ涢弮鍌涘闁绘梻鍘х€氬顭跨捄渚剱婵炲懎绻橀弻鏇㈠幢濡も偓閳ь剙缍婇、妤€鈹戠€ｎ亞顦悗骞垮劚濡瑩鎮￠埀顒勬⒑閸濆嫮肖闁告鍛潟闁跨喓濮撮崘鈧梺璺ㄥ枔婵嘲鐣烽敐澶嬬厵閻犺櫣灏ㄦΛ姘辩磼缂佹澧遍柣姘剁畺閹筹繝濡堕崶褜妲遍梺璇插缁嬫帡鈥﹂崼銉晪闁靛牆顦粈鍡涙煏閸繂顏紒鈧?濠电偞鍨堕幐鍝ョ矓閹绢喗鍋ら柕濞炬櫅閹?闂備焦瀵х粙鎴︽嚐椤栨氨鏆ら柛鈩兩戞刊鎾煙缁嬭法鐦庡〒姘ｅ亾鐎规洖婀遍埀顒婄秵娴滅偤寮冲顑芥斀闁稿本绋戦悘濠勭磼閳ュ啿鏆為悗鐢靛帶椤繈顢楅崘銊モ挄
  闂?闂傚倸鍊稿ú鐘诲磻閹剧粯鍋￠柡鍥ㄦ皑椤︼箓鏌涘Ο鑽も姇缂佸顦遍埀顒婄秵閸樼晫绮婃导瀛樺仯闁搞儜鍕垫闂佺硶鏅涘Λ妤勭亽闂佺偨鍎辩壕顓㈠焵?缂備胶铏庨崣搴ㄥ窗濞戙埄鏁囬悹鍥ф▕濞存牠鏌涢垾宕囩畾闁稿鎹囧顒傛偘閳ュ厖澹曢梺鍝勫暙濞层劎绮荤憴鍕弿婵犲灚鎸剧粙缁樹繆?闂備礁鎼€氼剛鈧稈鏅涘嵄闁硅揪绠戠粈鍐煕濞戝崬鐏ｉ柡瀣€搁湁婵犲﹤鍟ˉ锛勭磼缂佹ɑ绀堥柟鑼閹峰懘宕烽鐔峰瑎濠电偞鍨堕幐鎼侇敄閸緷?闂備焦鐪归崝宀€鈧凹鍙冮幃褔骞橀鑲╁€為梺缁樼懃閹虫劗绮?  闂備礁鎼悧婊堝礈濞戞瑦娅犳俊銈呮噹鐟欙箓鎮橀悙闈涗壕妞は佸叇搴ㄥ炊鐠虹儤鐏堝銈忕畱瀵墎绮嬪澶婂耿婵浜鎰版⒑閸濆嫷妫ラ柕鍫濇川閸炴挳鎮楅崹顐ｇ凡閻庢哎鍔戦崺鈧?- 闂備礁鎲＄敮鎺懨洪妶澶婂瀭?闂佸搫顦遍崕鎰板礈濞嗘挸鐤?缂傚倷绶￠崰妤呭磿閹惰棄绠氬璺烘湰婵吋銇勯幘璺盒ラ柣顓烇攻缁绘稓绱欓悩鍝勫帯闂佸疇顕ч崥瀣矙婢跺鍎熼柕蹇婃缁辨姊洪崫鍕妞わ富鍨堕幃鍧楀礋椤栨稑浠㈤梺鍝勵槼濞夋洟寮冲鑸电厱闊洤顑呮俊铏圭磼閺冣偓閹告娊骞婂☉娆愮秶闁告挆鍜佹Х濠电偛顕慨鎾箠韫囨艾鏆為梻浣规偠閸斿矂顢栭崼銉у祦闊洦绋戦惌妤呮煛瀹ュ啫濡介柣鎾寸懅閳ь剚顔栭崰鏍崲閹达箑鏋侀柛蹇氬亹閳绘棃鏌ц箛鏇熷殌闁搞倝浜堕弻锟犲醇椤愩垹顫╁┑鐘亾闁圭虎鍠栬繚?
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
    used; UI wording updated ("闁诲海鎳撻幉陇銇愰崘顭戞僵闁靛ě鍛紲濡炪倕绻愬ù椋庣矆閸曨垱鐓曢柟閭﹀墯閸ｄ粙鏌ｉ妶鍛棦闁?).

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
    result page refreshes in place (or a toast points to "闂備礁鎲￠敋婵☆偅顨夐妵鎰板醇閺囩偟顓洪梺褰掑亰閸犳牠骞? if the
    user navigated away). The "闂備礁鎲￠懝楣冩偋閸℃稒鍤?TeleAgent 闂佽崵濮村ú銈団偓姘煎墴瀹? button remains as a
    manual fallback.
  - **Import bridge**: the fallback dialog now reads "闁诲氦顫夐悺鏇犱焊椤忓娊褰掑幢濡⒈娲?TeleAgent
    闂備焦瀵х粙鎴︽偋閹版澘鍚规繝濠傜墕缁€澶愭煏婵炲灝鍔存俊鏌ヤ憾閺岋綁鎮欓崣澶樻闂佺厧鐏氶崹鍧楀极?, polls done every 30s, auto-merges the parsed paper
    into the library, closes itself and jumps to the exam page.
  - **Note bridge (闂佽崵濮村ú锕€煤閺嵮呮殼閹艰揪绲鹃崰鍡涙煥濠靛棙顥犻柍?/ 闂傚倷鐒︾€笛囨偡閳哄懌鈧倿宕愰悢缈犳睏闂佸湱鍎ゅ褰掑箲?**: prompts now say tasks are queued
    and generated automatically; the reports page already reads new
    reports live on open.
- All bridge copy updated to automatic semantics (no more "闂?TeleAgent
  濠电偞鍨堕幖鈺呭矗閳ь剚銇勯弴妤佹珚闁?).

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
  "闂備胶鎳撻悘姘跺箰閸濄儲顫?TeleAgent" button opens or focuses the client, with step-by-step
  instructions ("濠电姰鍨煎▔娑氣偓姘煎櫍楠炲啯绻濋崶褏鍊炲┑鐐村灦閿氱憸鏉款儑缁辨帡鎮▎蹇撴灓闁搞們鍊濋弻娑滅疀鐎ｎ亜濮嶉梺鐟扮畭閸ㄨ棄鐣?). No polling, no background service 闂?  purely user-triggered.

## [1.2.1] - 2026-12-07

### Fixed

- **Import bridge crash**: `ImportPaperView` referenced a non-existent
  `self.store` attribute while writing the TeleAgent parse task after a failed
  import, so the fallback path itself raised
  `'ImportPaperView' object has no attribute 'store'` and the user only saw
  "婵犵鍓濋妵婊堝磿閼碱剚鏆滈悗娑欘焽椤╃兘鎮归崶銊ョ祷妞ゎ偁鍊濋弻娑㈠箳閹惧灈妲堢紓鍌氬€归幐璇差嚗閸曨剚缍囨い鎰╁剾?. The view now exposes `store` like every other view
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
- **TeleAgent report bridge (闂備胶顢婄紙浼村磿闁秴绠熼柍鈺佸暟閳绘梹銇勯幘璺轰户濠?** (`cetapp/notes.py`, `views/notes.py`):
  a new "闂備胶顢婄紙浼村磿闁秴绠? page renders Markdown study reports written by the
  `sjzu-cet-express` skill into `notes/<id>.json` (`cet-teleagent-note/v1`).
  The wrongbook gains a "闂傚倷鐒︾€笛囨偡閳哄懌鈧倿宕愰悢缈犳睏闂佸湱鍎ゅ褰掑箲? button and each paper card a "闂佽崵鍠愰悷杈╁緤妤ｅ啯鍊? button;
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
  merged back into history on app startup or via the "闂備礁鎲￠懝楣冩偋閸℃稒鍤?TeleAgent 闂佽崵濮村ú銈団偓姘煎墴瀹?
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 闂備礁鎼悧婊堝礈濞嗗骏鑰块悗闈涙啞閸犲棝鏌涢弴銊ヤ簻闁诲繒鍠撻埀顒侇問閸犳煤濮椻偓楠炴牠宕妷锕€鏋傞梺鎸庣箓濡盯鍩€?from AI 闂佽崵鍠愰悷杈╁緤妤ｅ啯鍊?闂佽崵鍠愰悷銉ノ涘鍫稏閹艰揪绲剧€氭岸鏌涢埄鍐炬當闁?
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

> AI闂備焦鐪归崹濠氬窗閹版澘鍨?