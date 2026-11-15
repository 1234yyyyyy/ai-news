# -*- coding: utf-8 -*-
import json
d=json.load(open('data.json',encoding='utf-8'))
new=[
dict(id="anthropic-claude-code-projects-redesigned",date="2026-11-14",co="Anthropic",cos=["Anthropic"],types=["產品"],
 title="Claude Code 專案大改版：一個「協調者」分派多條雲端執行緒平行寫程式、開 PR，Pro／Max 先開放 Beta",
 url="https://claude.com/resources/articles/projects-redesigned",
 intro="Anthropic 11/14 宣布重新設計 Claude 的「專案」功能，從放檔案的資料夾變成能主動管事的對話：你設定目標（例如把結帳 API 的 p75 延遲降下來）和程式庫，Claude 會拆解工作、開出多條平行執行緒，每條都是一個獨立的 Claude Code 雲端工作階段、在自己的分支上跑測試並開 PR，最後由協調者彙整結果，也能用手機盯進度、離開電腦後繼續做。各執行緒共用專案記憶與檔案庫。首波 Beta 只給有用 Claude Code 雲端工作階段、且還沒有專案的部分 Pro 與 Max 用戶，下週擴大，Team／Enterprise 之後才上；官方提醒同時跑多條執行緒會更快用完額度，本機執行「很快推出」。",
 kw="Anthropic Claude Code Projects 專案 協調者 執行緒 平行 代理 雲端工作階段 PR 共用記憶 Pro Max Beta 寫程式"),
dict(id="openai-robotics-team-reorganized",date="2026-11-14",co="OpenAI",cos=["OpenAI"],types=["政策"],
 title="OpenAI 重組機器人團隊：研究員併入 Mark Chen 研究部門，押注 GPT-6 Astra 這類通用模型直接控制機器人",
 url="https://the-decoder.com/openai-reassigns-robotics-researchers-to-other-teams-as-general-purpose-models-might-make-specialized-robotics-ai-unnecessary/",
 intro="The Decoder 引述《財星》報導，OpenAI 把機器人研究員併入首席研究長 Mark Chen 的主研究團隊，應用機器人與硬體團隊則歸到 Greg Brockman 的 Applied 部門；決定之突然，連已訂好的機器人學習會議 CoRL 攤位都空著。OpenAI 事後澄清這是重組、機器人工作仍在繼續，不是像 2020 年那樣解散。背後原因是公司認為 GPT-6 Astra 等通用模型已能直接操控機器人：在 NVIDIA 的模擬測試中成功率 74.8%，高於最佳專用模型的 51%。報導並稱 Altman 目標 2027 年首次公開機器人展示。",
 kw="OpenAI 機器人 robotics 重組 Mark Chen Greg Brockman GPT-6 Astra 通用模型 CoRL 人形機器人 Fortune"),
dict(id="nvidia-petition-reinstate-huang",date="2026-11-14",co="NVIDIA",cos=["NVIDIA"],types=["政策"],
 title="逾 11.5 萬人連署要求 NVIDIA 讓黃仁勳復職，Musk、Epic 執行長 Sweeney、YC 的 Garry Tan 都簽了",
 url="https://techcrunch.com/2026/11/14/elon-musk-other-tech-execs-sign-petition-calling-on-nvidia-to-reinstate-jensen-huang/",
 intro="TechCrunch 報導，一份要求 NVIDIA 董事會讓剛下台的黃仁勳復職的連署，到 11/14（週六）下午已超過 11.5 萬人簽名，網站稱其中有 5,965 名現任員工、1,108 名前員工和 63,063 名股東，Elon Musk、Replit 執行長 Amjad Masad、Epic Games 執行長 Tim Sweeney、YC 執行長 Garry Tan 也在列。連署認為黃仁勳「沒有經過正當程序就被撤換」，要求在獨立調查查清事實期間先讓他回來。黃仁勳 11/12 辭職，NVIDIA 由財務長 Colette Kress 暫代執行長，本週股價大跌。",
 kw="NVIDIA 輝達 黃仁勳 Jensen Huang 連署 復職 Elon Musk Tim Sweeney Garry Tan 董事會 Colette Kress 執行長"),
dict(id="microsoft-aion-instruct-windows-local-model",date="2026-11-13",co="Microsoft",cos=["Microsoft"],types=["模型"],
 title="微軟 Windows 本機 AI 換新模型 Aion Instruct 取代 Phi Silica：上下文從 3.5K 拉到 32K，也開始支援 RTX 等獨顯",
 url="https://devblogs.microsoft.com/foundry-on-windows/aion-instruct-local-ai-windows-gpu/",
 intro="微軟 11/13 公布，Windows 內建的裝置端語言模型將由 Phi Silica 換成新的 Microsoft Aion Instruct：11 月下旬起透過 Windows Insider 推到 Copilot+ PC，正式版目標明年 1 月底。新模型輸入上下文上限從 3.5K token 提高到 32K，效能與資源使用更好，並加入隱形浮水印以符合部分地區的文字來源標示規定；同時擴大到 NVIDIA RTX 系列與 AMD RDNA4 等獨立顯卡，讓更多 Windows 電腦能在本機跑 AI。多數 App 不用改，但用自訂提示詞、LoRA 或解析模型輸出的 App 需重新驗證。",
 kw="Microsoft 微軟 Windows Aion Instruct Phi Silica 本機 AI 裝置端 小模型 Copilot+ PC NVIDIA RTX AMD GPU 浮水印 Windows Insider"),
dict(id="aws-workspaces-ai-agents-linux-win11-oauth",date="2026-11-13",co="Amazon",cos=["Amazon","Anthropic"],types=["產品"],
 title="AWS 讓 AI 代理操作桌面軟體的 WorkSpaces for AI Agents 支援 Linux 與 Windows 11，Claude Code、Kiro 可用 OAuth 直接連",
 url="https://aws.amazon.com/blogs/desktop-and-application-streaming/amazon-workspaces-for-ai-agents-adds-linux-windows-11-and-oauth-support/",
 intro="AWS 11/13 宣布，6 月上線、讓 AI 代理去操作 ERP、理賠系統、工程軟體這類沒有 API 的桌面程式的 Amazon WorkSpaces for AI agents，現在支援 Linux 和 Windows 11 環境；也支援標準 MCP OAuth 流程與 AWS 登入，Kiro、Claude Code 等支援 OAuth 的代理加上端點、在瀏覽器登入 AWS 帳號就能開始用，不必再設定金鑰，權限仍由原本的 IAM 控管。免費的 Agent Toolkit for AWS 也新增對應技能，教代理如何操作這些桌面工作階段。",
 kw="Amazon AWS WorkSpaces AI 代理 電腦操作 桌面 Linux Windows 11 OAuth MCP Claude Code Kiro Agent Toolkit 企業 自動化"),
dict(id="amazon-threat-intel-artex-ai-agents",date="2026-11-13",co="Amazon",cos=["Amazon"],types=["政策"],
 title="Amazon 資安團隊用誘餌抓到駭客的 AI 代理紀錄：以開源框架 ARTEX 自動偷 AI 金鑰、用深偽影片騙過交易所驗證",
 url="https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/",
 intro="Amazon 資安長 CJ Moses 11/13 發文，Amazon 偽裝成熱門大型語言模型 API 的誘餌感測網 MadPot，在 10/3～11/5 間收到駭客 AI 代理送來的請求，裡面帶著整場攻擊的記憶與工具紀錄。這些代理跑在開源滲透測試框架 ARTEX 上，分成規劃、執行、驗證等角色共用知識圖譜：最大一波是自動搜刮 GitHub、npm、容器映像裡外洩的 AI 模型金鑰，再用偷來的金鑰付推論費繼續找更多金鑰；另一波用即時深偽影片和偽造證件騙過兩家加密貨幣交易所的身分驗證。Amazon 以中等信心判斷是多個與中國有關的駭客團體，並公布入侵指標供企業自查。",
 kw="Amazon AWS 資安 威脅情報 MadPot 誘餌 ARTEX AI 代理 駭客 API 金鑰 竊取 深偽 deepfake KYC 加密貨幣 中國"),
dict(id="apple-homeview-siri-ai-on-sale",date="2026-11-13",co="Apple",cos=["Apple"],types=["產品"],
 title="Apple HomeView 開賣：7 吋螢幕的居家中控，內建新版 Siri AI、可認出 6 位家人，299 美元",
 url="https://www.apple.com/newsroom/2026/11/apple-homeview-available-today/",
 intro="Apple 11/13 起在美國、英國、加拿大、澳洲、紐西蘭、新加坡、印度開賣 HomeView，桌上型與壁掛型都是 299 美元。它有 7 吋 Liquid Retina 螢幕，由 Apple Intelligence 與全新 Siri AI 驅動，可播音樂、打 FaceTime、看監視器和控制智慧家電；能用臉認出最多 6 位家人並顯示各自的訊息、行事曆與提醒，Siri AI 也能理解畫面內容，搭配 iPhone、iPad 還能用到個人情境。個人內容只在認出本人、且其 iPhone 在附近並剛解鎖時才顯示。因 Siri AI 尚未在歐盟 iOS 上線，HomeView 暫不在歐盟販售。",
 kw="Apple 蘋果 HomeView 智慧家庭 中控螢幕 Siri AI Apple Intelligence 臉部辨識 FaceTime 智慧家電 299 美元 歐盟"),
dict(id="apple-intelligence-usage-packs-creator-studio",date="2026-11-13",co="Apple",cos=["Apple"],types=["價格方案"],
 title="Apple 開賣 49.99 美元「AI 用量包」：Creator Studio 月額度用完可加購，但沒說能多用幾次",
 url="https://www.techrepublic.com/article/news-apple-creator-studio-ai-usage-packs/",
 intro="TechRepublic 11/13 報導，Apple 推出 49.99 美元的 Intelligence Usage Packs，讓 Apple Creator Studio（含 Final Cut Pro、Logic Pro、Pixelmator Pro 等的創作者訂閱）用戶在每月 AI 額度用完後加購，首波從 Mac 版 Logic Pro 開始，其他 Creator Studio App 之後跟進。用量包一次購買、12 個月內有效，但 Apple 沒有保證能換到固定次數，實際能用多少取決於功能、請求複雜度與服務狀況。需搭配 Apple 晶片 Mac、macOS 27 以上，目前只在美、英、加、法、德、巴西、印度、墨西哥 8 國販售。",
 kw="Apple 蘋果 Apple Intelligence 用量包 Usage Pack Creator Studio Logic Pro AI 額度 加購 49.99 美元 訂閱 價格"),
dict(id="deepseek-full-app-api",date="2026-11-13",co="DeepSeek",cos=["中國大廠"],types=["產品"],
 title="DeepSeek 開放「全家桶」App API：聯網搜尋、檔案解析、語音一次給開發者，可 1:1 複製官方 App",
 url="https://www.yicai.com/news/103440560.html",
 intro="第一財經報導，DeepSeek 11/13 正式開放全家桶應用 API：在原有 API 打開對應參數，就能用到深度思考搜尋、檔案輸入等官方 App 裡的對話功能，語音與底層能力（OCR、語音辨識 ASR、語音合成 TTS 等）也開放獨立介面，可單獨或組合呼叫，開發者甚至能完整複製一個 DeepSeek App。據 PANews 整理，這些能力掛在 deepseek-flash（V4.1 Flash）上，工具呼叫在 token 費之外按次另外收費，官方也開源了一個輕量聊天前端示範。",
 kw="DeepSeek 深度求索 API 全家桶 聯網搜尋 檔案解析 OCR ASR TTS 語音 V4.1 Flash 開發者 中國"),
dict(id="google-a2ui-1-0-generative-ui",date="2026-11-11",co="Google",cos=["Google"],types=["產品"],
 title="Google 發表 A2UI 1.0 穩定版：讓 AI 代理用表單、圖表等原生介面回答，不再只丟一大段文字",
 url="https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/",
 intro="Google 11/11 發布開放協定 A2UI 的第一個穩定版 1.0，讓 AI 代理回答時改用可互動的畫面（例如要確認的表單、比較用的圖表），由各個 App 用自己的原生元件和設計系統畫出來，在網頁、Android、iOS 都有開源渲染 SDK，代理端提供 Python、TypeScript、Dart SDK。敏感資料在伺服器端綁定、不會送進模型，畫面也能邊生成邊串流顯示。Google 說 Atlassian、Alation、Bloomberg、字節跳動等已在用它開發。",
 kw="Google A2UI 生成式 UI generative UI 開放協定 AI 代理 介面 MCP Apps Android iOS SDK 開發者 Atlassian Bloomberg"),
]
ids={x['id'] for x in d}; urls={x['url'] for x in d}
for n in new:
    assert n['id'] not in ids and n['url'] not in urls, (n['id'], n['url'])
    assert n['date']>='2026-09-01'
d=sorted(new+d,key=lambda x:x['date'],reverse=True)
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d), 'added', len(new))
