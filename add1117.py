# -*- coding: utf-8 -*-
import json
d=json.load(open('data.json',encoding='utf-8'))
new=[
dict(id="openai-embedded-assessments-apollo-metr-transluce-goodfire",date="2026-11-16",co="OpenAI",cos=["OpenAI"],types=["政策"],
 title="OpenAI 首度讓四家外部安全機構「進駐」：Apollo、METR、Transluce、Goodfire 可看內部模型、訓練資料與監控紀錄",
 url="https://openai.com/index/our-first-phase-of-embedded-assessments/",
 intro="OpenAI 11/16 宣布與 Apollo Research、METR、Transluce、Goodfire 簽約，展開第一階段「嵌入式評估」：外部專家可長時間取得和內部研究員相同的資源，包括模型檢查點、原始碼、訓練與評測資料、監控系統和與工程師討論。Apollo 要檢驗模型會不會暗中違背開發者意圖、以及防護能否抓到，分四項主張逐一查證（訓練沒有鼓勵顛覆行為、紅隊測試引不出來、內部使用時沒發生、這類推理能被偵測）；METR 會檢查 OpenAI 史上最大規模強化學習訓練中的不當行為；Transluce 評估後訓練對齊測試的品質與涵蓋面；Goodfire 用可解釋性工具監看訓練過程。OpenAI 表示這也是履行《白宮超級智慧協議》中接受獨立評估的承諾，並訂有發表與負責任揭露的規則。",
 kw="OpenAI 安全 對齊 第三方評估 嵌入式評估 Apollo Research METR Transluce Goodfire 可解釋性 顛覆 subversion 強化學習 白宮 超級智慧協議"),
dict(id="openai-chatgpt-academic-researchers-200k",date="2026-11-16",co="OpenAI",cos=["OpenAI"],types=["價格方案"],
 title="OpenAI 擴大學術研究者計畫：目標 20 萬名研究人員免費用 ChatGPT Plus，11/23 開放申請、先到先得 5 萬份",
 url="https://openai.com/index/expanding-chatgpt-for-academic-researchers/",
 intro="OpenAI 11/16 宣布擴大 7 月起試辦的「ChatGPT for Academic Researchers」計畫，整體目標從 10 萬人加倍到全球 20 萬名研究人員。下一輪 11/23（週一）開放申請，改為符合資格者先到先得，發出 5 萬份名額，每份可讓申請人加 2 位合作者免費使用 ChatGPT Plus（最多 15 萬人）；試辦期給的是 Pro，但官方發現多數人用量在 Plus 額度內，所以改給 Plus 以擴大名額。試辦至今已有 33 國 2 萬名研究者加入，OpenAI 同時發表對 1,800 多位參與者的研究，受訪者估計沒有 AI 時同樣品質的研究要花將近兩倍時間；計畫資料預設不用於訓練模型。",
 kw="OpenAI ChatGPT 學術 研究人員 免費 ChatGPT Plus 科學 申請 先到先得 研究補助 大學 Academic Researchers 科研"),
dict(id="openai-chatgpt-healthcare-computer-use-agents-plugins",date="2026-11-16",co="OpenAI",cos=["OpenAI"],types=["產品"],
 title="ChatGPT for Healthcare 加入電腦操作代理：替醫護在病歷、排程、保險系統間點選輸入，另上 20 多個醫療外掛",
 url="https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare/",
 intro="OpenAI 11/16 宣布 ChatGPT for Healthcare 三項更新：一是電腦操作代理，能讀畫面、點選、打字，在醫院既有的病歷、排程、保險入口等軟體之間搬資料，處理轉診、出院規劃、事前授權和病人追蹤，已與 Abridge、Ambience、Cigna、CVS Health 等合作部署，可設定代理能用哪些系統、哪些步驟要人審核並留稽核紀錄；二是改進臨床搜尋，在超過 1,300 次醫師盲評中，新版在正確性、安全性、可執行性等 8 個面向都獲較高評分；三是新增 UpToDate Expert AI、Luma Health、Metriport、Stedi、TriZetto 等 20 多個醫療外掛。電腦操作代理已在 ChatGPT Work、Codex 和 API 提供，美國認證臨床醫師可免費用 ChatGPT for Clinicians。",
 kw="OpenAI ChatGPT for Healthcare 醫療 電腦操作代理 computer use 病歷 EHR 轉診 事前授權 臨床搜尋 外掛 UpToDate HIPAA ChatGPT for Clinicians"),
dict(id="lvmh-media-openai-partnership",date="2026-11-16",co="OpenAI",cos=["OpenAI"],types=["投資合作"],
 title="LVMH 旗下媒體集團與 OpenAI 結盟：《回聲報》《巴黎人報》《巴黎競賽》等 17 個品牌導入 ChatGPT Enterprise，內容進 ChatGPT",
 url="https://openai.com/index/lvmh-media-division-partnership/",
 intro="LVMH 集團媒體部門（Groupe Les Echos-Le Parisien）11/16 在巴黎宣布與 OpenAI 簽署策略合作，旗下包括 Les Echos、Le Parisien、Paris Match、Challenges、L'Opinion、L'Agefi、Radio Classique 等 17 個品牌、約 1,800 名員工（近 700 名記者）將導入 OpenAI 工具與 ChatGPT Enterprise，用於文件研究、比對與初步翻譯，並開發個人化產品；同時旗下報導會在 ChatGPT 回答相關問題時以摘要、節錄呈現，標明出處並附原文連結。該集團每月觸及法國超過 2,700 萬人。",
 kw="OpenAI LVMH Les Echos Le Parisien Paris Match 法國 媒體 新聞 授權 ChatGPT Enterprise 出版 記者 內容合作"),
dict(id="gemini-app-66-regional-voices",date="2026-11-16",co="Google",cos=["Google"],types=["產品"],
 title="Gemini App 推出 66 種地區口音語音：美式、英式、印度英語、印地語、巴西葡語、印尼語、韓語都有在地選項",
 url="https://blog.google/innovation-and-ai/products/gemini-app/regional-voices/",
 intro="Google 11/16 在 Android 與 iOS 的 Gemini App 推出 66 種新的地區語音，涵蓋美式英語、英式英語、印度英語、印地語、巴西葡萄牙語、印尼語和韓語等，各有在地化選項。官方說這些聲音調校成自然的說話節奏與清晰度，捕捉當地的語調、音高和抑揚頓挫，而不是誇張的口音。選定的聲音會套用到整個 App，包括 Gemini Live 對話、練習外語，以及在聊天中按「聆聽」朗讀回覆；可從 Gemini Live 的三點選單或 App 設定預覽和更換。這是 Google I/O 時預告的在地方言功能。",
 kw="Google Gemini App 語音 地區口音 方言 Gemini Live 朗讀 印度英語 韓語 印尼語 巴西葡萄牙語 Android iOS 語音助理"),
dict(id="gemini-notebook-interactive-sites",date="2026-11-16",co="Google",cos=["Google"],types=["產品"],
 title="Gemini Notebook 說一句「幫我做個網站」：把筆記和資料來源變成互動式網頁，做讀書圖解、數據儀表板、專案追蹤",
 url="https://blog.google/innovation-and-ai/products/gemini-notebook/interactive-sites/",
 intro="Google Labs 11/16 宣布 Gemini Notebook 可以把你的筆記、研究和來源資料直接變成互動式網站：在 Notebook 對話中輸入「make me a site」並描述用途即可，例如準備考試用的互動元素週期表或歷史時間軸、探索季度業績的互動儀表板、列出任務與期限的專案追蹤表；做好後可在新分頁操作或分享給別人。功能即日起在網頁版對全球 18 歲以上 Gemini Notebook 使用者（含 Google Workspace 訂閱者）推出，手機 App 稍後支援。",
 kw="Google Gemini Notebook 互動網站 網頁 儀表板 時間軸 讀書 學習 專案追蹤 Google Labs Workspace 筆記 資料來源"),
dict(id="gemini-app-history-training-controls",date="2026-11-16",co="Google",cos=["Google"],types=["政策"],
 title="Gemini App 改隱私設定：可保留聊天紀錄但不拿去訓練模型；關掉紀錄後對話仍會保存約兩個月",
 url="https://blog.google/innovation-and-ai/products/gemini-app/updated-controls/",
 intro="Google 11/16 宣布更新 Gemini App 的控制項：新設定讓使用者可以保留 Gemini 聊天紀錄，同時選擇不讓這些紀錄用來訓練生成式 AI 模型，仍可調整保存期限、手動檢視或刪除紀錄。另一項改變是，如果關掉新的「紀錄」設定，之後的對話仍會保存約兩個月，用於回應你、處理意見回饋，以及保護 Google、使用者和大眾的安全。新設定將在未來幾週於全球 Gemini App 陸續推出。",
 kw="Google Gemini App 隱私 聊天紀錄 模型訓練 退出 設定 資料保存 兩個月 安全 控制項 個資"),
dict(id="nvidia-board-not-considering-huang-return",date="2026-11-16",co="NVIDIA",cos=["NVIDIA"],types=["政策"],
 title="CNBC：NVIDIA 董事會不考慮讓黃仁勳回任，專注調查他是否危及國安；川普則說樂見他回來",
 url="https://www.cnbc.com/2026/11/16/nvidia-ceo-jensen-huang.html",
 intro="CNBC 11/16 引述知情人士報導，NVIDIA 董事會沒有考慮、也沒有在討論讓黃仁勳回任執行長，重心放在由律師事務所 Wachtell Lipton 主導的調查，釐清他的行為是否危及國家安全或公司機密。FT 週末報導黃仁勳曾與盟友討論回鍋，但 Altimeter 的 Brad Gerstner 說黃仁勳沒跟他談過這件事。要求他復職的線上連署已達 18 萬人，Musk、YC 執行長 Garry Tan、Epic 執行長 Tim Sweeney 都表態支持；川普 11/16 則對記者說他樂見黃仁勳回任，認為國安「沒有受到威脅」。董事會上週五表示仍在挑選獵頭公司。",
 kw="NVIDIA 輝達 黃仁勳 回任 董事會 調查 Wachtell Lipton 國安 連署 川普 Trump 執行長 接班 Brad Gerstner"),
dict(id="amd-completes-world-labs-fei-fei-li",date="2026-11-16",co="AMD",cos=["其他"],types=["投資合作"],
 title="AMD 完成收購李飛飛的 World Labs：李飛飛出任 AMD 執行副總裁兼首席科學家，直接向蘇姿丰報告",
 url="https://newsroom.amd.com/news/amd-completes-acquisition-world-labs/",
 intro="AMD 11/16 宣布完成收購 AI 研究公司 World Labs，把頂尖模型研究團隊納入，與 AMD 工程師一起規劃下一代硬體、軟體和系統，服務開放 AI 生態系。World Labs 專門開發能生成和模擬互動式 3D 環境的「世界模型」，以及機器人學習與模擬技術；創辦人李飛飛加入 AMD 擔任執行副總裁兼首席科學家，直接向董事長暨執行長蘇姿丰報告。蘇姿丰表示，要打造驅動超級智慧時代的基礎設施，必須把運算平台和模型一起最佳化。World Labs 團隊會繼續做基礎模型研究。",
 kw="AMD World Labs 李飛飛 Fei-Fei Li 收購 首席科學家 蘇姿丰 Lisa Su 世界模型 3D 機器人 模擬 AI 晶片 開放生態系"),
dict(id="microsoft-work-iq-dragon-copilot-ga",date="2026-11-16",co="Microsoft",cos=["Microsoft"],types=["產品"],
 title="微軟 Dragon Copilot 正式支援 Work IQ：醫師看診時可直接查自己 Outlook、Teams、SharePoint 裡的資訊並附出處",
 url="https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/work-iq-now-generally-available-in-dragon-copilot/4573674",
 intro="微軟 11/16 宣布 Work IQ 在醫療 AI 助理 Dragon Copilot 正式上線（GA）。看診時相關資訊常散落在 email、Teams 聊天、SharePoint 和 OneDrive，現在醫師可以直接在 Dragon Copilot Chat 裡查詢這些 Microsoft 365 資料並看到原始來源，例如找出某臨床試驗的 email、整理收案條件並草擬邀請病人的訊息，或從 Teams 訊息查出今天心臟科誰值班（會指出哪則更新取代了原班表）。醫師需先同意授權才會存取 Microsoft 365 資料，功能用 Copilot Credits 按用量計費，需由管理員啟用並設定帳單。",
 kw="Microsoft 微軟 Dragon Copilot Work IQ 醫療 醫師 臨床 Microsoft 365 Outlook Teams SharePoint Copilot Credits 正式上線 GA"),
]
ids={x['id'] for x in d}; urls={x['url'] for x in d}
for n in new:
    assert n['id'] not in ids and n['url'] not in urls, (n['id'], n['url'])
    assert n['date']>='2026-09-01'
d=sorted(new+d,key=lambda x:x['date'],reverse=True)
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d), 'added', len(new))
