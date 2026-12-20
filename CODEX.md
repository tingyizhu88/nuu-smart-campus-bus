# Codex 開發提示詞｜聯大智慧校園公車

在同一專案依序貼入。每階段可獨立驗收。

## 1　先做能跑的查車流程

```text
請閱讀 README.md 全文，以資深全端工程師身分直接建立可執行的聯大智慧校園公車 PWA。先檢查現有檔案，保留使用者修改與規格書。使用 Python、Flask（app.py 提供 create_app 與 app）、Gunicorn、Git 版控 CSV 與 JSON、原生 HTML/CSS/JS 與 pytest。提供鎖定版本的 requirements.txt、.env.example、.gitignore、啟動與測試說明。
完成四區起訖、交換、現在時間、指定日期時間、三類車、最近三班、更多結果、錯過重查及裝置收藏。首頁 360px 寬無水平捲動，米白底、墨綠主色、茶褐強調，繁中、大字、鍵盤可操作。提供 manifest、圖示及只快取靜態介面的 service worker。
建立獨立 demo 資料，固定模擬上課日苗栗前站往八甲有 07:20 延長、07:40 5815 往彎瓦、08:20 延長，另做明確標記的跨校區測試資料。正式模式禁止載入示範資料。實作 README 第 04 節練習與答錯提示。實際啟動、執行測試，回報網址、修改檔案、測試結果和缺漏。
```

## 2　建立可信的班表與匯入工具

```text
依 README 第 05、06 節建立 services/schedule_service.py、data/nuu_rules.json 與各資料檔。相容 erping_bus.csv、bajia_bus.csv 四欄及 Big5，另補前站與高鐵逐班站序。依第 08 節撰寫測試，補齊 API 和共用查班函式。以實際上車站時間篩選，同班可上站序須小於可下站序。未知站時另列基準站資訊。分辨完整、部分、無資料、已過末班與不允許搭乘。實作 CSV 匯入 CLI，支援 UTF-8 BOM 與 CP950，驗證欄位、時間、重複站序、來源、日期、上下車與未對應站牌，逐列回報，提供 dry-run、發布、回滾。禁止從備註猜出未提供的班次。
用 pytest 驗證 07:25 首班 07:40、07:40 含當班、07:41 改列 08:20、跨午夜、假日排除一般專車、指定收假四班、補課週不自動加班、臨時停駛優先、同校區、只下不上、反向或跳站、缺校曆、過期班表和匯入失敗保持原版。執行測試並修正失敗。
```

## 3　站牌導引與班次圖表

```text
讀取 README 的站牌規則，實作 Leaflet 地圖和可獨立使用的文字清單。從班次卡進入只突出可搭的正確方向與側別，標記八甲六站權限，加入前站候車提示。未核實的座標不得產生導航。保留底圖署名。主動點選才請求定位，拒絕時可手選，不上傳精確位置。步行時間先用自填值。
用 Chart.js 呈現同日起訖每小時班數、最長空檔和文字表格，可篩車種及點時段。以班次 ID 去重，缺資料不能畫成零，少於兩班不計班距。測試圖表合計等於整日唯一班次數，並以手機尺寸測試拒絕定位、地圖載入失敗與練習模式退出。
```

## 4　問答與即時資料

```text
建立 services/ai_assistant.py 和 services/tdx_service.py。模型金鑰從 OPENAI_API_KEY 或 GEMINI_API_KEY 讀取。完成 POST /api/ask。先做 FAQ 和結構化工具，再加入可選模型，依 README 實作公告 RAG、來源引用和 JSON Schema 唯讀工具。使用者問題與公告內容皆不得更改工具權限。限制輸入長度、速率和逾時，輸出跳脫 HTML。問「今晚收假回學校」須補足起訖，問教職員證明不得套學生規則。測試過渡期截止、來源衝突與無金鑰。
先查 TDX 官方資料確認 5815 實際分類與站牌映射，未確認時只提供 iBus 入口。以後端環境變數 TDX_CLIENT_ID、TDX_CLIENT_SECRET 取 token，按回應效期快取。實作逾時、限流、過期與方向不符時回退表定。用 mock 測試，不把模擬動態放到正式頁。列出已實測與尚未驗證的整合。
```

## 5　準備 GitHub 與 Render 部署

```text
請檢查前四階段成果，建立 GitHub Actions 工作流程，在 PR 和 main push 執行 pytest、班表一致性檢查及手機版端對端測試。建立 render.yaml、DEPLOY.md，說明 GitHub 儲存庫連接、Render Web Service 建立、環境變數、備份與回滾。建置用 pip install -r requirements.txt，啟動用 gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120，健康檢查 /healthz。以 Git 版本發布班表，禁止依賴容器本機寫入保存更新。設定 main 通過 CI 後部署。
排除 .env、資料庫檔、權杖、原始訪談個資。實測乾淨安裝、匯入、啟動、健康檢查、查班、問答降級與版本回滾。列出尚需設定的變數名稱，不輸出密鑰。這階段只準備檔案與驗證，不推送、不建立付費資源、不對外發布。
```

部署設定參考 [Render Flask](https://render.com/docs/deploy-flask) 與 [Render 部署觸發條件](https://render.com/docs/deploys)。
