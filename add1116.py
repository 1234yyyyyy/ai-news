# -*- coding: utf-8 -*-
import json
d=json.load(open('data.json',encoding='utf-8'))
new=[
dict(id="openai-science-blog-standard-model-lattice",date="2026-11-15",co="OpenAI",cos=["OpenAI"],types=["模型"],
 title="OpenAI 開科學部落格，首篇客座文：物理學家與 GPT-6 Astra 合作，提出整套粒子物理「標準模型」的晶格定義候選",
 url="https://openai.com/index/step-toward-defining-the-standard-model/",
 intro="OpenAI 11/15 開設科學部落格，專門刊登科學家用 AI 做出的研究成果、方法教學和第一手心得，並回顧近幾個月模型在數學、物理、生物的成果（例如上千個 GPT-Rosalind 代理 32 分鐘分析數百萬個小鼠腦細胞資料）。首篇客座文由加州大學聖塔芭芭拉分校粒子理論組負責人 Nathaniel Craig 撰寫：他原本有解題策略卻證不出來，與 GPT-6 Astra 合作後，由 Astra 把策略變成具體建構並主導詳細證明，提出把整個標準模型放到離散時空「晶格」上的候選定義。難點在於弱作用力左右手不對稱（手徵理論），過去一直很難放上晶格。",
 kw="OpenAI 科學部落格 science blog GPT-6 Astra 物理 標準模型 Standard Model 晶格 lattice 手徵 弱作用力 Nathaniel Craig 證明 AI 科研"),
dict(id="bessent-nvidia-dramatic-shakeup-outside-ceo",date="2026-11-15",co="NVIDIA",cos=["NVIDIA"],types=["政策"],
 title="美財長 Bessent 要 NVIDIA「大幅改組」、找外部人當執行長，質疑公司是否靠可疑對中銷售衝營收",
 url="https://www.cnbc.com/2026/11/15/bessent-nvidia-ceo-lutnick-megaspeed.html",
 intro="CNBC 報導，美國財政部長 Bessent 11/15（週日）上 Fox News 時呼籲 NVIDIA「大幅改組」，董事會應從公司外部找下一任執行長，並暗示其他高層也該接受出口管制合規的檢視：「如果這是一家銀行，主管機關早就進駐、很多主管會被撤換。」他也質疑 NVIDIA 在中國營收下滑時新加坡營收暴增，以及 2025 年 11 月起不再單獨揭露新加坡營收。黃仁勳 11/12 因與涉嫌替中國從事間諜活動、任職新加坡 Megaspeed 的女子關係曝光而辭職，Megaspeed 被懷疑違反出口管制轉運 NVIDIA 晶片到中國；Bessent 也重申川普的紅線是不賣比 H200 更先進的晶片給中國。",
 kw="NVIDIA 輝達 黃仁勳 Bessent 財政部長 執行長 外部 CEO 改組 Megaspeed 出口管制 中國 新加坡營收 Lutnick H200"),
dict(id="nvidia-investors-letter-huang-return",date="2026-11-14",co="NVIDIA",cos=["NVIDIA"],types=["政策"],
 title="NVIDIA 兩大股東 Altimeter、Atreides 致信董事會：慢慢找新執行長，保留黃仁勳回任的可能",
 url="https://www.cnbc.com/2026/11/14/nvidia-investors-jensen-huang-return-board-letter.html",
 intro="CNBC 報導，Altimeter Capital 執行長 Brad Gerstner 在 X 上公開一封由他和 Atreides Management 的 Gavin Baker 共同署名的信，要求 NVIDIA 董事會以「緩慢、審慎、從容」的方式處理接班，評估所有選項，包括「黃仁勳回任的可能」；信中說暫代執行長 Colette Kress 能把公司帶好，但創辦人「有權在事實查清前，不被急著取代」，並沒有要求立刻讓他復職。兩家基金 6 月底合計持有約 21.3 億美元 NVIDIA 股票。另外有聯名信要求商務部長 Lutnick 到眾議院情報委員會就 Megaspeed 作證。",
 kw="NVIDIA 輝達 黃仁勳 回任 股東 Altimeter Brad Gerstner Atreides Gavin Baker 董事會 接班 Colette Kress Megaspeed"),
dict(id="tencent-hy-realtime-voice-model",date="2026-11-13",co="騰訊",cos=["中國大廠"],types=["模型"],
 title="騰訊混元發表即時語音模型 Hy Realtime：會唱歌、能自己呼叫工具，已上元寶語音通話",
 url="https://www.yicai.com/news/103440081.html",
 intro="第一財經報導，騰訊混元 11/13 發布全新即時語音模型 Hy Realtime，在語音理解、遵循指令、講話像真人等基本對話能力表現優異，並新增代理式工具呼叫（例如邊聊邊上網查資料）與唱歌能力，對方中途改口也聽得懂。模型已在騰訊元寶的語音通話和騰訊客服上線，近期會上騰訊雲、以 API 對外提供；後續將加強雙向同時說話、長期個人化記憶等能力。",
 kw="騰訊 Tencent 混元 Hy Realtime 即時語音 語音模型 語音通話 唱歌 工具呼叫 代理 元寶 騰訊雲 API 客服 中國"),
dict(id="deepmind-pardig-satweave-weather-datasets",date="2026-11-13",co="Google",cos=["Google"],types=["產品"],
 title="Google DeepMind 開放 WeatherNext 3 背後的兩套資料：全球衛星雲圖 SatWeave 與 AI 降雨資料 PARDIG",
 url="https://deepmind.google/blog/opening-the-datasets-behind-our-ai-weather-models/",
 intro="Google DeepMind 11/13 公開訓練 AI 天氣模型 WeatherNext 3 用的兩套基礎資料，提供歷史檔案和即時串流給研究者與開發者。SatWeave 把多顆地球同步氣象衛星（GOES、Meteosat、Himawari）的影像拼成每小時更新、17 個頻道的全球雲圖，讓模型每小時就能重新預報，而不是 6 小時一次，歷史資料超過 10 年。PARDIG 是用 AI 從 NASA GPM 衛星雷達推算的全球降雨資料，約 10 公里、每 15 分鐘一格，平均約 5 小時更新；官方稱在美、歐、日雷達與 3.6 萬個測站驗證下，中小雨偵測能力比 NASA 的 IMERG-Final 高 30% 以上，極端降雨也抓得更準。",
 kw="Google DeepMind WeatherNext 3 天氣預報 氣象 衛星 SatWeave PARDIG 降雨 資料集 開放 NASA GPM 洪水 氣候"),
dict(id="anthropic-opus-5-5-default-knowledge-work",date="2026-11-12",co="Anthropic",cos=["Anthropic"],types=["產品"],
 title="Claude Opus 5.5 成為 Pro、Max、Ultra、Team 的預設模型：Anthropic 建議刪掉「想仔細一點」，用中等思考就好",
 url="https://claude.com/resources/articles/using-claude-opus-5-5-as-your-daily-driver-for-knowledge-work",
 intro="Anthropic 11/12 宣布 Claude Opus 5.5 已是 Pro、Max、Ultra、Team 方案的預設模型，建議把它當研究、分析、寫報告與做簡報和試算表的日常主力，並說明各模型分工：Haiku 5.5 做快速查詢與大量雜事、Sonnet 5.5 做說明清楚的小任務、Fable 5.2 留給長時間的超難工作。Opus 5.5 永遠開著思考，由「努力程度」控制想多久，預設是中等；官方內部測試中，中等的 Opus 5.5 在寫程式與知識工作評測追平或超過開到高的 Opus 5，所以建議刪掉提示裡「想仔細一點」這類字句，回覆會更快開始、品質沒有明顯下降。官方也提醒，越貴的模型會越快用完方案額度。",
 kw="Anthropic Claude Opus 5.5 預設模型 Pro Max Ultra Team 努力程度 effort 思考 知識工作 Sonnet 5.5 Haiku 5.5 Fable 5.2 提示詞"),
dict(id="meta-infra-chief-janardhan-departs-dave-brown",date="2026-11-11",co="Meta",cos=["Meta"],types=["政策"],
 title="Meta 基礎設施負責人 Janardhan 明年初卸任，交棒前 AWS 資深副總 Dave Brown 管千億美元資料中心",
 url="https://www.cnbc.com/2026/11/11/meta-infrastructure-departure-aws-cloud.html",
 intro="CNBC 取得內部備忘錄，Meta 基礎設施主管暨工程共同負責人 Santosh Janardhan（2009 年加入）將在 2027 年離開，「是時候交棒了」，接手的是 7 月才從 AWS 跳槽來的前資深副總 David Brown，將在 Meta Compute 計畫下正式領導基礎設施，該計畫由總裁 Dina Powell McCormick 與 Daniel Gross 主導。Janardhan 會協助交接到 2027 年第一季。Meta 預估今年資本支出 1,350 億至 1,450 億美元，第三季自由現金流為負 21.2 億美元，標普 10 月底已把 Meta 信用評等展望調為負向，投資人對 AI 資料中心支出的檢視越來越嚴。",
 kw="Meta 基礎設施 Santosh Janardhan Dave Brown AWS Meta Compute 資料中心 資本支出 人事異動 Dina Powell McCormick Daniel Gross"),
dict(id="deepmind-alphaproof-code-signal-verification",date="2026-11-10",co="Google",cos=["Google"],types=["模型"],
 title="Google DeepMind 推 AlphaProof Code：AI 代理 4 週就用數學證明 Signal 加密協定的實際程式碼是安全的",
 url="https://deepmind.google/blog/introducing-alphaproof-code/",
 intro="Google DeepMind 11/10 發表形式化驗證框架 AlphaProof Code：人類專家和多個模型一起把 Signal 協定的安全目標寫成數學規格，再由 Gemini Carbon 驅動的代理寫出超過 600 萬行 Lean 證明，只有約 1% 需要人再看，其餘由 Lean 自動檢查。證明一路驗到裝置上實際執行的編譯後機器碼，涵蓋前向保密、身分驗證、裝置被入侵後仍能恢復安全等性質，全程只花 4 週，以往這種工作要專家團隊好幾年。測試時故意放回兩個已修好的舊漏洞，系統都證明出有漏洞版本不安全。官方稱這是首次以任何方法完整驗證這種大規模部署協定的實作。",
 kw="Google DeepMind AlphaProof Code 形式化驗證 Lean 證明 Signal 加密 資安 Gemini Carbon AI 代理 機器碼 Google Messages WhatsApp"),
dict(id="meta-muse-apple-watch-wear-os",date="2026-11-09",co="Meta",cos=["Meta"],types=["產品"],
 title="Meta AI 代理 Muse 上 Apple Watch 和 Wear OS 手錶：可用語音通話、文字或聽寫叫它辦事",
 url="https://techcrunch.com/2026/11/10/metas-ai-agent-muse-lands-on-apple-watch-and-wear-os/",
 intro="TechCrunch 報導，Meta 11/9（週一）宣布把 AI 代理 Muse 帶到 Apple Watch 與 Android 的 Wear OS，使用者可以直接在手錶上用語音通話、傳文字或聽寫跟 Muse 互動。距離 Muse 推出 iPad 專用 App 才一個月；Muse 9 月上架 App Store，可連帳號幫你管 email、會議、帳單，訂位、買菜、購物，上線 40 天內美國下載量就破 1,000 萬，是史上第 12 個做到的 App。Meta 近期也接連推出 Spaces 小程式與美國用戶的 Avatar 視訊聊天。",
 kw="Meta Muse AI 代理 Apple Watch Wear OS 智慧手錶 語音 聽寫 iPad 下載量 Spaces Avatar 消費者 AI"),
dict(id="alibaba-t-head-spin-off-hk-listing",date="2026-11-10",co="阿里巴巴",cos=["中國大廠"],types=["晶片"],
 title="阿里巴巴公告分拆 AI 晶片子公司平頭哥赴港獨立上市，港交所已同意，上市後仍是阿里子公司",
 url="https://www.hkexnews.hk/listedco/listconews/sehk/2026/1110/2026111001062_c.pdf",
 intro="阿里巴巴 11/10 在港交所公告，建議分拆全資子公司平頭哥（上海）技術股份有限公司在香港聯交所主板獨立上市，港交所已確認可以進行；平頭哥 9/11 已以保密形式遞交上市申請，將以全球發售 H 股（香港公開發售加機構配售）方式上市，上市後預計仍是阿里子公司。阿里稱平頭哥是中國領先的全棧資料中心晶片供應商，分拆可讓投資人分開評估兩邊價值、讓平頭哥自行到股權與債務市場籌資。發售規模、架構和阿里持股比例尚未確定，仍需港交所上市委員會批准與中國證監會備案。",
 kw="阿里巴巴 Alibaba 平頭哥 T-Head AI 晶片 分拆 上市 港交所 H 股 資料中心晶片 中國 半導體 IPO"),
]
ids={x['id'] for x in d}; urls={x['url'] for x in d}
for n in new:
    assert n['id'] not in ids and n['url'] not in urls, (n['id'], n['url'])
    assert n['date']>='2026-09-01'
d=sorted(new+d,key=lambda x:x['date'],reverse=True)
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d), 'added', len(new))
