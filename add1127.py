# -*- coding: utf-8 -*-
import json
d=json.load(open('data.json',encoding='utf-8'))
new=[
dict(id="openai-gpt6-protein-design",date="2026-11-24",co="OpenAI",cos=["OpenAI"],types=["模型"],
 title="OpenAI：GPT-6 不必靠專門生物模型，就能設計蛋白質形狀和胺基酸序列；實驗室測到可結合目標",
 url="https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/",
 intro="OpenAI 11/24 發表預印本，指出 GPT-6 系列不必呼叫專門的生物模型，只靠推理和通用程式工具就能設計新的蛋白質立體結構和胺基酸序列。官方說內部研究模型在多項蛋白質設計任務上達到或超過專門模型，研究人員也能用提示指定蛋白質要接在哪、長成什麼形狀。與 Onava 的實驗室測試中，依據 GPT-6.2 設計做成的蛋白質在五個目標上都出現結合證據，改造後的抗體也仍能結合；專門模型有協助提供序列和篩選待測候選。OpenAI 說這是朝「用白話描述分子要做什麼、再設計候選去實驗室驗證」走的一步，同時會依準備度框架評估生物安全風險。",
 kw="OpenAI GPT-6 蛋白質 藥物設計 生物 胺基酸 實驗室 Onava 抗體 預印本 生物安全 模型"),
dict(id="nvidia-board-reinstates-jensen-huang",date="2026-11-23",co="NVIDIA",cos=["NVIDIA"],types=["政策"],
 title="NVIDIA 董事會一致通過讓黃仁勳立即回任總裁、執行長並重返董事會，獨立調查仍會進行到底",
 url="https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director",
 intro="NVIDIA 11/23 宣布，董事會一致通過立即讓黃仁勳回任總裁暨執行長，並重新擔任董事。董事長 Harvey Jones 說，董事會與黃仁勳多次對談後，信服他的坦誠和領導能力，過程中也聽取美國政府高層意見， accordingly 認為回任不構成國安風險。調查黃仁勳是否遭外國情報機關鎖定的獨立董事委員會會繼續進行到底，黃仁勳承諾配合；董事會另設由獨立董事組成的國安與出口管制委員會，並開始尋找新的長法規遵循長，向提名與公司治理委員會報告。Colette Kress 卸下代理執行長、續任財務長，Jones 續任董事長。",
 kw="NVIDIA 輝達 黃仁勳 回任 執行長 董事會 Harvey Jones Colette Kress 國安 出口管制 調查 法規遵循"),
dict(id="openai-cisco-shirudo",date="2026-11-23",co="OpenAI",cos=["OpenAI"],types=["產品"],
 title="OpenAI 與 Cisco 推出開源防護執行環境 Shirudo：用 eBPF 在 Linux 系統還來不及打補丁時先擋住漏洞",
 url="https://openai.com/index/introducing-shirudo/",
 intro="OpenAI 與 Cisco 11/23 推出開源專案 Shirudo（日文「盾」的意思），讓維運人員在補丁還沒測完、也不想重啟服務時，先對正在跑的 Linux 系統加上暫時防護。它用 eBPF 在作業系統裡觀察可疑行為，針對會暴露漏洞的路徑攔截，同時盡量放行正常請求；防護程式要先經過密碼學簽章、Linux eBPF 驗證器檢查，也可用 TPM 留下載入或移除紀錄。官方舉例：用 Codex 產生的防護，在不必重啟的情況下擋住針對 Elasticsearch 的 Java4Shell 攻擊。授權是 BSD 2-Clause，BPF 程式另採 BSD 與 GPL 雙授權，邀請開發者和資安人員一起改。",
 kw="OpenAI Cisco Shirudo 開源 資安 eBPF Linux 補丁 漏洞 Java4Shell Elasticsearch TPM Codex"),
dict(id="meta-muse-uk",date="2026-11-23",co="Meta",cos=["Meta"],types=["產品"],
 title="Meta 個人 AI 代理 Muse 登陸英國：可在核准後寄信、購物、訂行程，18 歲以上免費使用",
 url="https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/",
 intro="Meta 11/23 宣布個人 AI 代理 Muse 在英國上線，18 歲以上可在 iOS、Android、muse.ai 和 WhatsApp 使用，大多數功能免費，想增加用量可另訂方案。Muse 由 Muse Spark 模型驅動，可在已連接的 App 和網站上規劃、填表、追退款，工作可在關掉 App 後繼續，寄信或付款前會先徵求同意；付款可用 Stripe 的 Onelink 代理錢包或 Shopify 的 Shop Pay，官方說它看不到密碼和真實卡號，每位使用者有獨立的雲端虛擬電腦，對話預設不進 Meta 廣告系統，訓練用途可在設定關閉。英國合作對象包括 Marks & Spencer、ASOS、Currys、easyJet、Jet2、Sainsbury's 等，之後也會上 Meta AI 眼鏡。",
 kw="Meta Muse 英國 個人代理 Muse Spark WhatsApp Stripe Onelink Shop Pay 購物 寄信 隱私"),
dict(id="amazon-decart-optimization-stack",date="2026-11-23",co="Amazon",cos=["Amazon"],types=["投資合作"],
 title="Amazon 簽約買下 Decart 最佳化技術，共同創辦人與研究團隊將加入，用來加速 Trainium 和推論",
 url="https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization",
 intro="Amazon 11/23 宣布已簽約買下 Decart Optimization Stack（DOS）的專有技術，並讓共同創辦人 Dean Leitersdorf、Moshe Shalev、Orian Leitersdorf 及其 AI 研究與工程團隊加入 Amazon。官方說雙方自 2025 年合作以來，已在 Trainium 上用軟硬體一體的方法做出成績，這次收購是為了進一步壓低訓練和推論成本、強化自研晶片。基礎 AI 模型、自研晶片與量子運算資深副總裁 Peter DeSantis 表示，AI 的躍進往往來自把每顆晶片用得更徹底。交易仍須通過例行交割條件和監管核准。",
 kw="Amazon AWS Decart 收購 Trainium 推論 自研晶片 最佳化 Dean Leitersdorf 投資合作"),
dict(id="anthropic-ipo-close",date="2026-11-20",co="Anthropic",cos=["Anthropic"],types=["投資合作"],
 title="Anthropic 完成 IPO：每股 83 美元、股票代號 ANT，公司實收約 916 億美元，另向 AMD、Google、NVIDIA 等私募 260 億",
 url="https://www.anthropic.com/news/ipo-close",
 intro="Anthropic 11/20 宣布完成上市：以每股 83 美元發行合計 11.27 億股 A 類普通股（含承銷商全數行使的 1.47 億股增售權），其中公司出售約 11.03 億股、既有股東出售約 2,365 萬股。公開發行總額約 935 億美元，公司實收約 916 億美元，股東出售部分公司沒有收款。A 類股已於 11/19 在 Nasdaq Global Select Market 以代號 ANT 掛牌。同時以同樣 83 美元私募出售 3.13 億股 N 類股給 AMD、Broadcom、Google、Micron、Microsoft、NVIDIA 和 TSMC Partners，總額約 260 億美元；公開發行加私募的總額約 1,195 億美元（皆未扣除承銷與費用）。相關登記聲明已於 11/18 生效。",
 kw="Anthropic IPO 上市 ANT Nasdaq 83美元 私募 AMD Google NVIDIA Microsoft Broadcom TSMC Micron 股票"),
dict(id="gemini-computer-use-mac",date="2026-11-19",co="Google",cos=["Google"],types=["產品"],
 title="Gemini App 的 Mac 版可代操電腦：在隔離視窗裡幫你點選、打字、填表，動作要先經你核准",
 url="https://blog.google/innovation-and-ai/products/gemini-app/computer-use-mac/",
 intro="Google 11/19 宣布 Gemini App 的 Mac 版加入電腦操作功能：用一句話交代跨本機檔案、桌面軟體和網站的多步驟工作，Gemini 會在隔離的背景視窗裡幫你點選、打字、開選單和填表，聊天裡可看即時預覽，主畫面和滑鼠不會被搶走。你可以決定它能用哪些 App、隨時暫停，並在關鍵步驟先核准。官方舉例包括批次調色、從 PDF 抽出尺寸地址去填運費表、把多個儀表板的數據做成 Google 簡報，或幫你整理照片上架拍賣。即日起以英文在美國推出，須為 18 歲以上個人 Google 帳號、Apple 晶片 Mac、macOS Sequoia 15.0 以上，並訂閱 Google AI Plus、Pro 或 Ultra。",
 kw="Google Gemini Mac 電腦操作 computer use Apple 晶片 代操 填表 簡報 美國 Google AI Plus"),
dict(id="gemini-4-neon",date="2026-11-18",co="Google",cos=["Google"],types=["模型"],
 title="Google 發表 Gemini 4 Neon：100 萬 token 上下文，每百萬輸入 3 美元、輸出 15 美元，主打又快又省的前沿模型",
 url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/",
 intro="Google DeepMind 11/18 發表 Gemini 4 Neon，定位在 Gemini 4 家族裡介於較大的 Carbon 和較快的 Hydrogen 之間，主打複雜寫程式、知識工作與科學流程，要在較低成本下做完長任務。官方公布價格為每百萬輸入 token 3 美元（快取輸入 0.15 美元，九五折）、每百萬輸出 15 美元，上下文 100 萬 token。在 Artificial Analysis Intelligence Index 的 xhigh 思考設定得到 61 分、總排第 3，Vals Index 第 2；也強調多步驟遵從指示、以及內部測試中迄今最低的捏造率。即日起在 Gemini API、Google AI Studio、Gemini for business，以及付費 Pro／Ultra 的 Antigravity 和 Gemini App 推出。專文 11/23 有更新。",
 kw="Google Gemini 4 Neon DeepMind 模型 API 價格 100萬上下文 Antigravity Carbon Hydrogen 寫程式"),
dict(id="microsoft-mai-code-2",date="2026-11-17",co="Microsoft",cos=["Microsoft"],types=["模型"],
 title="微軟在 Ignite 推出 MAI Code 2 和 Code 2 Flash：主打日常寫程式，已進 GitHub Copilot",
 url="https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/",
 intro="微軟 11/17 在 Ignite 發表兩款寫程式模型：MAI Code 2 針對把程式送到正式環境、除錯、跨檔修改、整個專案推理和畫面介面；Code 2 Flash 則走高流量的說明、小改和反覆修正。官方在四項常用企業寫程式評測上平均宣稱，Code 2 可達到 GPT-6.1 Sol 約 98% 的表現、成本約四成，也可達到 Claude Opus 5.5 約 96% 的表現、成本約 5%；但附註成本是用五折促銷價計算，該促銷價將於 2027 年 5 月 17 日加倍。兩款模型已在 GitHub Copilot 提供，Code 2 Flash 也在 Microsoft Foundry 限量預覽。官方另說由 Flash 再優化出的 MAI Work Flash，已用於 Excel、PowerPoint、Word、Teams 和 FabricIQ。",
 kw="Microsoft 微軟 MAI Code 2 Flash GitHub Copilot Ignite 寫程式 模型 Foundry 促銷價"),
dict(id="microsoft-ignite-copilot-home-autopilot",date="2026-11-17",co="Microsoft",cos=["Microsoft"],types=["產品"],
 title="微軟 Ignite：Copilot 的 Home 和 Office 正式上線，Autopilot 開始向 Frontier 客戶推出，可在 Teams 裡被 @提及並接手例行工作",
 url="https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/",
 intro="微軟 11/17 在 Ignite 宣布 Copilot 的 Home（把 Chat 和 Cowork 放在同一起點）以及 Office in Copilot 正式上線；Code 會在數週內正式推出，用來託管應用程式的 Copilot Managed Runtime 也已正式提供。Autopilot 是常駐在租戶裡、有自己身分、記憶和工具的自主代理，可在 Teams、Outlook、聊天、頻道和文件裡像同事一樣被 @提及，能盯頻道、追信、跑例行工作和管專案，不必每次先等提示；每個 Autopilot 有獨立的 Microsoft Entra Agent ID 和指定管理人，IT 可限制權限或隨時封鎖，登入和動作會記在它自己的名下。Autopilot 即日起開始向 Frontier 客戶推出。官方同時擴大 Agent 365 的花費控管與商業分析。",
 kw="Microsoft 微軟 Copilot Ignite Home Autopilot Cowork Office Agent 365 Entra Frontier Teams Outlook"),
]
ids={x['id'] for x in d}; urls={x['url'] for x in d}
for n in new:
    assert n['id'] not in ids and n['url'] not in urls, (n['id'], n['url'])
    assert n['date']>='2026-09-01'
d=sorted(new+d,key=lambda x:x['date'],reverse=True)
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d), 'added', len(new))
