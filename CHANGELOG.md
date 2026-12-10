# Changelog

All notable changes to this project are documented here.

## [1.4.5] - 2026-12-10

### Fixed — 精听播放「格式错误」/ 卡住不播
- 新增统一播放层 `cetapp/audio_playback.py`：先用 PyAV 读真实容器/编码，再交给播放器；
  播放不再阻塞等待 `Audio.play()` 返回（该调用在部分环境下永不返回），改为用播放器
  的 state/position 事件确认已开始播放，彻底消除「点一下就卡住/误报格式错误」。
- 播放失败自动转码兜底：用 PyAV 解码成 PCM WAV（缓存于数据目录）后重试一次，WAV 是
  桌面播放器必然支持的格式；失败时给出可操作的中文提示（含真实编码、采样率、时长）。
- 精听页新增「音频诊断」，失败时可直接看到文件路径、容器/编码、采样率、时长。
- 修复 `_ensure_audio`/`_play_async` 旧实现里的播放器复用与状态竞态问题。
- 恢复 `--self-check` 入口，打包产物可在 CI 中自检全部运行时依赖。

## [1.4.1] - 2026-12-08

### Changed 鈥?鍐呯疆璇嶅簱鎵╁厖鑷冲畬鏁村ぇ绾茶妯?
- **绂荤嚎璇嶅簱鍥涚骇 1842 鈫?4031 璇嶏紝鍏骇 1350 鈫?2605 璇?*锛堝悎璁＄害 6.6k 璇嶆潯锛夛細
  - 鏁版嵁婧愶細[ECDICT](https://github.com/skywind3000/ECDICT)锛圡IT锛変腑甯?`cet4`/`cet6`
    澶х翰鏍囩鐨勮瘝鏉★紝鍙栧叾闊虫爣/璇嶆€?涓枃閲婁箟瀛楁锛?  - 瀛橀噺鏍稿績璇嶅簱锛坰jzu-cet-express 鍚屾簮 1842/1350锛?*鍘熸牱淇濈暀**鈥斺€旇瘝鏍硅瘝缂€銆?    涓婚銆侀珮棰?涓/浣庨棰戠骇涓庢棦鏈夋帓搴忓叏閮ㄤ笉鍙橈紝銆岄珮棰戣瘝 1500銆嶅鍑虹粨鏋滀笉鍙橈紱
  - 鏂板澶х翰璇嶉绾ф爣銆屽ぇ绾层€嶏紝鎺掑簭鍏滃簳鍦ㄤ綆棰戜箣鍚庯紙涓嶆尋鍗犻珮棰戞锛夛紝鏌ヨ瘝椤?    寰芥爣姝ｅ父鏄剧ず锛涘叚绾ф柊澧炶瘝宸插仛璺ㄧ骇鍘婚噸锛堜笌鍥涚骇閲嶅鑰呬笉閲嶅娣诲姞锛夛紱
  - 璇嶆潯鍐呭幓閲嶆牎楠岄€氳繃锛堝ぇ灏忓啓涓嶆晱鎰燂級锛岄噴涔夊唴鐨勫琛?瀛楅潰杞箟宸插帇骞炽€?
## [1.4.0] - 2026-12-08

### Changed 鈥?AI 璋冪敤鍙岄€氶亾锛氬鍏?瑙ｆ瀽/閿欓/璇勫垎寮归€夋嫨妗嗭紙TeleAgent vs 澶栭儴 AI锛?
- **閫氶亾閫夋嫨妗?*锛堟柊 `channel.py`锛夛細瀵煎叆璇曞嵎銆佽瘯鍗疯В鏋愩€侀敊棰樺綊绾炽€佷氦鍗?  璇勫垎锛堝啓浣?缈昏瘧锛夊洓绫昏皟鐢ㄧ粺涓€鍏堝脊銆岄€夋嫨澶勭悊鏂瑰紡銆嶁€斺€?  - **TeleAgent 澶勭悊锛堟帹鑽愶紝闅忔椂鍙敤锛?*锛氭部鐢ㄥ師妗ユ柟寮忥紙钀?pending 浠诲姟
    鈫?鑷姩鍞ら啋瀹㈡埛绔?鈫?瑙﹀彂璇濉壀璐存澘锛屽紩瀵肩矘璐村彂閫侊級锛岃涓轰笉鍙橈紱
  - **澶栭儴閰嶇疆 AI 澶勭悊**锛歟xe 鍐呯疆 AI 閾捐矾锛?*AI 鏈厤缃椂閫夐」缃伆**
    锛堢伆鏄?+銆屾湭閰嶇疆銆嶅窘鏍?+銆屽幓閰嶇疆 AI銆嶆寜閽級銆?- **瀵煎叆閾捐矾鏀归€?*锛坄views/import_paper.py` + `pdf_import.py`锛夛細
  - 鍒犻櫎"鏈湴瑙勫垯寮曟搸浼樺厛"鐨勯粯璁ゅ鍏ヨ矾寰勶紙`build_imported_paper` 鏂板
    `use_rules` 鍙傛暟锛屽鍏ラ〉鍥哄畾浼?`False`锛涙ā鍧椾笌鍗曟祴淇濈暀渚?CLI 鑷锛夛紱
  - 閫?TeleAgent锛歚_import_via_teleagent` 绔嬪嵆钀芥ˉ浠诲姟+鍞ら啋+妗ュ紩瀵煎脊绐?    锛堝惈 done 杞鑷姩鍏ュ簱锛夛紱
  - 閫夊閮?AI锛氳蛋 pypdf 鎻愬彇 + 瑙嗚 OCR + `parse_cet_text` + AI 绛旀/
    瑙ｆ瀽/鑼冩枃澧炲己锛?*澶辫触涓嶅啀鑷姩钀芥ˉ**锛屾彁绀烘敼閫?TeleAgent銆?- **浜ゅ嵎璇勫垎鏀归€?*锛坄views/paper_exam.py`锛夛細纭浜ゅ嵎涓旀湁涓昏棰樹綔绛旀椂
  寮归€氶亾妗嗭紱TeleAgent=璇勫垎浠诲姟钀芥ˉ锛堟湰杞殏璁?0 鍒嗭紝鍐欏洖鑷姩鍚堝苟锛夛紝
  澶栭儴 AI=鏈満 15 鍒嗗埗璇勫垎锛堝崟棰樺け璐ヤ粛鑷姩杞ˉ鍏滃簳锛夛紱瓒呮椂鑷姩浜ゅ嵎
  淇濇寔鑷姩妯″紡锛圓I 鍙敤鈫扐I锛屽惁鍒欑洿鎺ヨ惤妗ワ級锛涙棤涓昏棰樹笉寮规銆?- **璇曞嵎瑙ｆ瀽/閿欓褰掔撼鏀归€?*锛坄paper_exam.py` + `wrongbook.py` +
  鏂?`ai_notes.py`锛夛細閫夊閮?AI 鏃剁敱鏈満 AI 鐩存帴鐢熸垚 Markdown 鎶ュ憡锛?  瀛樺叆 `notes/`锛堜笌鎶€鑳芥ˉ浜х墿鍚屾瀯锛屾姤鍛婇〉鍗虫椂鍙锛宍generated_by`=
  澶栭儴閰嶇疆 AI锛夈€?
### Changed 鈥?鍒掕瘝缈昏瘧鏀逛负榧犳爣闄勮繎灏忕獥锛堜粎澶栭儴 AI锛?
- `app.py`锛氶€変腑鏂囨湰鍚庝笉鍐嶅脊鍏ㄥ睆 BottomSheet锛屾敼涓?**overlay 娴眰灏忕獥**锛?  `Win32 GetCursorPos + ScreenToClient + GetDpiForWindow` 鍙栭紶鏍囬€昏緫鍧愭爣
  瀹氫綅锛堣竟缂樿嚜鍔ㄥす鍙栵紝闈?Windows/鎺㈡祴澶辫触閫€鍥炵獥鍙ｄ腑閮級锛汚I 鏈厤缃湪灏忕獥
  鍐呯粰鍑恒€屽幓閰嶇疆 AI銆嶅叆鍙ｏ紱缈昏瘧澶辫触灏忕獥鍐呮姤閿欙紱60 绉掓棤鎿嶄綔鑷姩鍏抽棴銆?  锛堝凡瀹炴祴 Flet 1.0.5 `page.overlay` + `Container(left/top)` 缁濆瀹氫綅鐢熸晥銆傦級

### Added 鈥?鏌ヨ瘝锛堝涔犻〉绗洓娈碉級+ 璇嶅簱瀵煎嚭

- **鍐呯疆鍥涘叚绾ц瘝搴?*锛堟柊 `cetapp/vocab.py` + `assets/vocab/*.csv`锛夛細
  CET4 1842 璇?/ CET6 1350 璇嶏紙鍚煶鏍?璇嶆€?閲婁箟/璇嶆牴璇嶇紑/涓婚/棰戠骇锛夛紝
  鍏ㄧ绾匡紱CSV 涓?sjzu-cet-express 鎶€鑳藉悓婧愩€?- **鏌ヨ瘝鍒嗘**锛堟柊 `views/dictionary.py`锛屽涔犻〉鏂板銆屾煡璇嶃€嶏級锛?  鍓嶇紑鑱旀兂鎼滅储 鈫?璇嶆潯鍗★紙棰戠骇/绾у埆寰芥爣銆侀噴涔夈€佽瘝鏍广€佷富棰橈級鈫?鍔犲叆鍗曡瘝鏈紱
  銆孉I 渚嬪彞涓庢淳鐢熻瘝銆嶏紙鏂?`ai_agent.word_details`锛屼腑鑻变緥鍙?娲剧敓璇嶆棌锛夛紱
  AI 鏈厤缃椂鎸夐挳缃伆骞跺紩瀵艰缃€?- **璇嶅簱瀵煎嚭**锛堝崟璇嶆湰椤点€岃瘝搴撳鍑恒€嶈彍鍗曪級锛氬鍑烘墍鏈夊洓绾?鍏骇鍗曡瘝
  锛?842/1350锛夈€佸洓绾ч珮棰戣瘝 1500銆佸叚绾ч珮棰戣瘝 1500锛堥珮棰戜紭鍏堝彇瓒?1500锛?  鍏骇鍏ㄩ噺 1350锛夛紱UTF-8-BOM CSV 鈫?`<鏁版嵁鐩綍>/exports/`锛屽鍑哄悗鑷姩鎵撳紑銆?
### Fixed

- Flet 1.0.5 鍏煎锛歚PopupMenuItem` 闇€鐢?`content=`锛堜笉鏀寔 `child`/`text`锛夈€?
## [1.3.0] - 2026-12-08

### Added 鈥?璁剧疆绯荤粺 / 鍥炴敹绔?/ PDF 瀵煎嚭 / 鑻规灉椋庨噸璁捐锛堝姛鑳介浂鍒犳敼锛?
- **璁捐绯荤粺閲嶆瀯锛圓pple 绠€绾﹂锛?*锛歚theme.py` 閲嶅啓涓恒€屾椿浠ょ墝銆嶆灦鏋?鈥斺€?  浠ょ墝杩愯鏃跺彲鎹紝`apply()` 鎶婃柊鑹叉澘鍚屾鍐欏洖鎵€鏈夊凡鍔犺浇瑙嗗浘妯″潡锛?  鎹㈣偆鍗虫椂鐢熸晥銆佹棤闇€閲嶅惎銆傛祬鑹?娣辫壊鍙屼腑鎬ц壊鏉?脳 6 缁勫己璋冭壊锛?  绾壊闈?+ hairline 鍒嗗壊 + iOS 绯荤粺鑹茬殑鏂扮粍浠跺瑙傦紙鎸夐挳/瀵艰埅/鍗＄墖/
  鍒嗘鎺т欢鍏ㄩ儴閲嶇粯锛夛紝绐楀彛鏍囬鏍忚窡闅忔槑鏆椼€?- **璁剧疆绯荤粺锛堟柊椤甸潰锛?*锛氬瑙傛ā寮忥紙娴呰壊/娣辫壊锛夈€佸己璋冭壊锛堣嫻鏋滆摑/闈?
  闈?绮?姗?鐭冲ⅷ锛夈€佸瓧浣撴棌銆佸叏灞€瀛楀彿锛堢揣鍑?鏍囧噯/澶?鐗瑰ぇ锛岄€氳繃瀵?  Text/TextField/Dropdown 鐨勮交閲忔瀯閫犺ˉ涓佸疄鐜帮級銆侀潰鏉垮己搴︼紱
  鍥炴敹绔欏紑鍏筹紱AI 璁剧疆鍏ュ彛锛涙暟鎹洰褰曠洿杈撅紱鍏充簬涓庨殣绉佽鏄庛€傚叏閮?  鍋忓ソ淇濆瓨鍦ㄦ湰鍦?user_data.json銆?- **鍥炴敹绔?*锛氶敊棰?/ 鍗曡瘝 / 瀵煎叆璇曞嵎 / 瀛︿範鎶ュ憡鐨勫垹闄ゆ敼涓哄垵姝ュ垹闄?鈥斺€?  鏉＄洰杩涘叆 `recycle_bin.json`锛堣瘯鍗锋枃浠跺師鍦颁繚鐣欎粎浠庡垪琛ㄩ殣钘忥紱鎶ュ憡鏂囦欢
  绉诲叆 `recycle_notes/`锛夛紝璁剧疆椤靛彲閫愭潯鎭㈠銆佸交搴曞垹闄ゆ垨涓€閿竻绌猴紱
  褰诲簳鍒犻櫎鏃舵墠鐗╃悊鍒犻櫎鏂囦欢銆傝缃腑鍏抽棴鍥炴敹绔欏嵆鍥炲埌 v1.2.x 鐩存帴鍒犻櫎
  琛屼负銆?- **PDF 瀵煎嚭锛堥浂鑱旂綉锛?*锛氶敊棰樻湰锛堝惈棰樼洰/閫夐」/绛旀瀵圭収/瑙ｆ瀽锛夈€佸崟璇嶆湰
  锛堣瘝鏉″崱锛夈€佸涔犳姤鍛婏紙Markdown 杞帓锛氭爣棰?琛ㄦ牸/鍒楄〃/寮曠敤锛変笁绫绘湰鍦?  瀵煎嚭锛況eportlab + Windows 绯荤粺涓枃瀛椾綋鍐呭祵锛岃緭鍑哄埌 `exports/` 骞惰嚜鍔?  鎵撳紑銆?- **瀵艰埅鍚堝苟**锛氬埛棰?+ 鍗曡瘝 + 閿欓 鈫?銆屽涔犮€嶏紙iOS 鍒嗘鎺т欢鍒囨崲锛屼笁璺敱
  鐓у父鐩磋揪锛夛紱鎶ュ憡 + 鎴愮哗 鈫?銆屾姤鍛娿€嶏紱鐙珛 AI 鍏ュ彛骞跺叆銆岃缃€嶃€傞《鏍?  浠?8 椤规敹鏁涗负 5 椤广€傛棫璺敱鍏ㄩ儴淇濈暀鍏煎锛堥椤靛揩鎹峰崱銆佸閮ㄨ烦杞笉鍙楀奖鍝嶏級銆?
### Compatibility

- 鎵€鏈夋棫鍔熻兘锛堟ā鑰?鍒烽/绮惧惉/瀵煎叆妗?璇勫垎妗?鎶ュ憡妗?閿欓閲嶅仛/AI 鍒掕瘝锛夎涓?  淇濇寔涓嶅彉锛沗paper_questions`銆丼tore API 涓庢棦鏈夋暟鎹牸寮忓畬鍏ㄥ吋瀹广€?
## [1.2.6] - 2026-12-08

### Changed 鈥?鍚姏璇嗗埆褰诲簳鍘昏仈缃戯紙鍞竴鍐呯疆妯″瀷锛屾仮澶?寮€绠卞嵆鐢?锛?
- **鍒犻櫎鍏ㄩ儴妯″瀷涓嬭浇浠ｇ爜**锛歚listening_media.py` 涓嶅啀鍖呭惈浠讳綍缃戠粶璺緞
  锛坲rllib 涓嬭浇/閲嶈瘯/hf-mirror 绔偣鏁翠綋绉婚櫎锛岀害 75 琛岋級銆傝瘑鍒ā鍨嬪彧鏈?  faster-whisper-base.en 涓€涓紝闅忓畨瑁呭寘鍐呯疆锛圫etup 瑁呭叆 `{app}\models\`锛?  dist 鍏嶅畨瑁呯増鍚岀洰褰曡嚜甯?`models\`锛夛紱瑙ｆ瀽椤哄簭 = 鏈満缂撳瓨 鈫?鍐呯疆鍓湰锛?  涓よ€呯殕缂虹洿鎺ユ姤閿欐彁绀洪噸瑁呪€斺€?*浠讳綍鎯呭喌涓嬮兘涓嶅彲鑳藉彂璧锋垨寮瑰嚭涓嬭浇**銆?- **绉婚櫎 small.en 鍙€夋ā鍨?*锛氬巻鍙茶缃噷娈嬬暀鐨?small.en 鑷姩鍥為€€涓?  base.en锛涙ā鍨嬩笅鎷変粎鍓?base.en锛堝唴缃級銆傘€屽紑濮嬪垎鏋愩€嶄笉鍐嶅嚭鐜颁笅杞界‘璁ゆ銆?- **鍏煎鏃х紦瀛樻爣璁?*锛氭棭鏈熼缃紦瀛樺啓鍏ョ殑 `{"model_bin": ...}` 鏍囪閲嶆柊
  瑙嗕负鏈夋晥銆傛鍓嶆柊鏍煎紡鏍￠獙鎶婅繖绫荤紦瀛樿鍒や负"涓嶅瓨鍦?锛屽嵆浣挎ā鍨嬪畬濂戒篃浼氬脊
  鍑?闇€瑕佸厛涓嬭浇璇嗗埆妯″瀷"纭妗嗏€斺€旇繖姝ｆ槸"鏄庢槑鍐呯疆浜嗚繕瑕佹眰涓嬭浇"鐨勬牴鍥狅紝
  鏈増鍚屾椂淇浜嗚繖鏉¤矾寰勩€?- 鍒囧垎/杞啓/绮惧惉璁粌娴佺▼涓庢棦鏈夊疄鐜板畬鍏ㄤ竴鑷达紝浠呮ā鍨嬭幏鍙栨柟寮忔敼涓虹函鏈湴銆?
## [1.2.5] - 2026-12-07

### Changed

- **ASR model bundled with the installer (restore "works out of the box")**:
  the listening drill previously required a one-time model download
  (default `small.en`, ~461 MB from hf-mirror) before the first analysis;
  on machines where the download kept failing the drill was unusable.
  - The Setup installer now ships `faster-whisper-base.en` (139 MB) into
    `{app}\models\faster-whisper-base.en\`; the model resolution order is
    app-data cache 鈫?bundled copy 鈫?(legacy) download fallback, so a fresh
    install transcribes immediately with zero network access.
  - `DEFAULT_MODEL` switched from `small.en` to `base.en`; the model picker
    keeps `small.en` as an explicit opt-in (download dialog only appears for
    non-bundled models).
  - `listening_media.py` gains `bundled_model_dir()` / `bundled_files_ok()` /
    `model_available()`; `analyze_audio` reports whether the bundled copy was
    used; UI wording updated ("宸插氨缁紙鍐呯疆锛?).

## [1.2.4] - 2026-12-07

### Changed

- **Event-driven bridge wake-up (replaces scheduled-task polling)**: the previous
  design relied on a TeleAgent cron job scanning `ai_bridge/pending` every 5
  minutes 鈥?slow (up to 5 min latency), always-on, and out of the user's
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
    is already copied) 鈥?or just say it 鈥?and the single-run processing starts
    immediately; no 5-minute wait, nothing running in the background.
  - Import/notes score dialogs updated to the new wording; the trigger phrase
    is also embedded in the bridge task payload (`trigger` field).
  - Result side is unchanged: the existing 30s done-watchers keep merging
    scores/papers/notes automatically once TeleAgent writes them back.

## [1.2.3] - 2026-12-07

### Changed

- **Fully automatic bridge ("zero manual steps")**: every TeleAgent bridge
  flow is now automatic end to end 鈥?no trigger phrases, no manual merges.
  - **Score bridge**: after a paper submit that falls back to the bridge,
    the app polls the done directory every 30s; once TeleAgent writes the
    scores back they are merged into the record automatically and the
    result page refreshes in place (or a toast points to "鍘嗗彶鎴愮哗" if the
    user navigated away). The "鍚堝苟 TeleAgent 璇勫垎" button remains as a
    manual fallback.
  - **Import bridge**: the fallback dialog now reads "宸茶浆浜?TeleAgent
    锛堣嚜鍔ㄥ鐞嗕腑锛?, polls done every 30s, auto-merges the parsed paper
    into the library, closes itself and jumps to the exam page.
  - **Note bridge (璇曞嵎瑙ｆ瀽 / 閿欓褰掔撼)**: prompts now say tasks are queued
    and generated automatically; the reports page already reads new
    reports live on open.
- All bridge copy updated to automatic semantics (no more "鍦?TeleAgent
  涓鈥?).

## [1.2.2] - 2026-12-07

### Fixed

- **Import hang on scanned PDFs**: the legacy re-parse path could spin for a
  very long time on garbled text extracted from scanned papers (progress stuck
  around 45% with no way out). When the rules engine fails and no AI gateway
  is configured, the import now raises immediately and hands over to the
  TeleAgent bridge instead of re-parsing the same text a second time.
- **Bounded work**: the rules-engine call (extract + structural parse) now
  runs in a worker thread with a 90s bound, and the legacy parser with a 60s
  bound 鈥?the dialog can never hang forever.

### Added

- **TeleAgent client integration ("exe knows where the agent is")**:
  `find_teleagent()` / `launch_teleagent()` in `cetapp/skill_bridge.py`
  detect the TeleAgent desktop client (user override via
  `<data_dir>/agent_path.json` 鈫?common install roots 鈫?registry uninstall
  entries). After a failed import falls back to the bridge, a dialog with an
  "鎵撳紑 TeleAgent" button opens or focuses the client, with step-by-step
  instructions ("澶勭悊鍥涘叚绾у鍏ヤ换鍔?). No polling, no background service 鈥?  purely user-triggered.

## [1.2.1] - 2026-12-07

### Fixed

- **Import bridge crash**: `ImportPaperView` referenced a non-existent
  `self.store` attribute while writing the TeleAgent parse task after a failed
  import, so the fallback path itself raised
  `'ImportPaperView' object has no attribute 'store'` and the user only saw
  "妗ユ帴浠诲姟鍒涘缓澶辫触". The view now exposes `store` like every other view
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
- **TeleAgent report bridge (鎶ュ憡涓績)** (`cetapp/notes.py`, `views/notes.py`):
  a new "鎶ュ憡" page renders Markdown study reports written by the
  `sjzu-cet-express` skill into `notes/<id>.json` (`cet-teleagent-note/v1`).
  The wrongbook gains a "閿欓褰掔撼" button and each paper card a "瑙ｆ瀽" button;
  both write self-contained `ai_bridge/pending/` note tasks (kind=note,
  note_type=analysis|error) that TeleAgent turns into reports via the skill's
  new `bridge_note.py` (local word-frequency / long-sentence / wrong-item
  draft stats, then curated Markdown), readable in-app via the report center
  with live refresh 鈥?no merge, no restart, no network. `write_note_task` /
  `pending_note_tasks` added to `cetapp/skill_bridge.py`; unit tests included.

## [1.1.0] - 2026-12-06

### Added

- **Rules-engine import pipeline** (`cetapp/rules_engine.py`, ported from the
  `sjzu-cet-express` skill engine): three-tier PDF text extraction
  (pdftotext `-layout` 鈫?PyMuPDF optional 鈫?pypdf), structural parsing with
  precise gaps (question number + line number, never guessed), KEYS grid
  sampling verification, passage splitting, and a converter into
  `cet-glass-paper/v1`. Import now prefers this local, zero-AI, seconds-fast
  path; the previous pypdf+AI pipeline remains as automatic fallback when gaps
  are non-empty (behavior preserved).
- **TeleAgent data bridge** (`cetapp/skill_bridge.py`): when AI is not
  configured, submitting an exam writes a pending writing/translation scoring
  task to `ai_bridge/pending/`. The `sjzu-cet-express` skill (TeleAgent) scores
  it against the CET 15-point rubric and writes `ai_bridge/done/`; scores are
  merged back into history on app startup or via the "鍚堝苟 TeleAgent 璇勫垎"
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 鏈湴瑙勫垯寮曟搸瑙ｆ瀽 from AI 瑙ｆ瀽/瑙嗚璇嗗埆.
- Import metadata records the used engine (`rules` / `legacy`) and any gaps.

## [1.0.0] - 2026-11-01

### Added

- Liquid-glass Flet UI with responsive desktop/mobile navigation.
- Full mock exam flow: writing, listening audio, split-pane reading, translation.
- Absolute deadline countdown, autosave/resume, auto-submit, and history.
- AI selection translation with a persistent wordbook.
- AI writing/translation scoring (CET 15-point scale 鈫?106.5).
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

> AI鐢熸垚
