# 模擬任務定義與執行結果

> 10 個 Skill 的模擬任務場景、原始 Skill 執行流程、Skill-0 轉換後執行流程

---

## 模擬任務 1：PDF Skill — 從 PDF 擷取表格資料

### 任務描述
使用者提供一份含有財務報表的 PDF 檔案，要求擷取其中的表格並輸出為 Excel 格式。

### 原始 Skill 執行流程
1. 使用者提供 PDF 檔案路徑
2. 確認 PDF 存在
3. 判斷任務為「讀取/擷取」
4. 使用 pdfplumber 擷取表格
5. 轉換為 DataFrame
6. 輸出 Excel 檔案
7. 驗證輸出

**執行判斷依據**：自然語言描述「Extract tables → DataFrame → Excel」
**決策點**：工具選擇（pdfplumber vs pypdf）基於隱含經驗

### Skill-0 執行流程
1. `r_002`：Check PDF Exists → boolean:true
2. `r_001`：Determine Task Type → classification:read
3. `r_003`：Check PDF Is Scanned → boolean:false（有可選取文字）
4. `a_002`：Extract Tables from PDF（io_read, deterministic:true）
5. `d_003`：Output Quality Assurance — 驗證輸出完整性
6. 對應 execution_path #1

**執行判斷依據**：結構化規則鏈 r_002→r_001→r_003→a_002→d_003
**決策點**：r_003 明確區分掃描 PDF vs 可選取文字 PDF

---

## 模擬任務 2：DOCX Skill — 編輯外部文件並追蹤變更

### 任務描述
使用者收到同事的合約草稿 (.docx)，需要修改若干條款並標記追蹤變更。

### 原始 Skill 執行流程
1. 判斷為「編輯現有文件」
2. 識別為外部文件（需追蹤變更）
3. 閱讀 editing.md 指引
4. 執行 `python scripts/office/unpack.py contract.docx unpacked/`
5. 編輯 document.xml，只標記實際變更文字
6. 插入 `<w:ins>` / `<w:del>` 標籤（含 author/date）
7. 執行 `python scripts/office/pack.py unpacked/ output.docx --original contract.docx`
8. 使用智慧引號實體

**決策點**：何時用追蹤變更 vs 直接編輯——基於「editing others' documents」的描述性指引

### Skill-0 執行流程
1. `r_001`：Determine Operation Mode → classification:edit_existing
2. `d_004`：Read Docs Before Editing（constraint：必須先讀指引）
3. `a_002`：Unpack DOCX to XML（io_read）
4. `r_002`：Check If External Document → boolean:true（外部文件）
5. `a_004`：Edit Document XML（transform）
6. `a_006`：Insert Tracked Changes（transform，immutable: w:ins, w:del）
7. `a_005`：Pack XML to DOCX（io_write）
8. `d_001`：Minimal Precise Edits（principle）
9. 對應 execution_path #3

**決策點**：r_002 明確判斷是否為外部文件→自動觸發追蹤變更路徑

---

## 模擬任務 3：XLSX Skill — 建立季度財務模型

### 任務描述
使用者要求建立一個含公式的季度營收預測試算表，包含假設欄位與自動計算。

### 原始 Skill 執行流程
1. 使用 pandas 處理資料結構
2. 使用 openpyxl 建立 xlsx 並套用格式
3. 插入 Excel 原生公式（非 Python 計算）
4. 套用財務色彩編碼（藍=輸入、黑=公式）
5. 隔離假設至專用儲存格
6. 執行 `scripts/recalc.py` 重新計算
7. 驗證無 #REF!, #DIV/0! 等錯誤
8. 確認未使用 `data_only=True`

**決策點**：是否使用 Excel 公式 vs Python 硬編碼——基於文字描述「always use Excel formulas」

### Skill-0 執行流程
1. `a_001`：Read Spreadsheet Data（若有參考資料）
2. `a_002`：Create Formatted Spreadsheet（io_write, tool: openpyxl）
3. `a_003`：Insert Excel Formulas（compute, immutable: Excel native）
4. `a_004`：Apply Financial Formatting（transform, immutable: color_code system）
5. `r_001`：No Hardcoded Values in Formulas → boolean:true
6. `r_003`：Never Use data_only=True on Save → boolean:true
7. `a_005`：Recalculate Formulas（external_call）
8. `a_006`：Verify Formula Output（io_read）
9. `r_002`：Zero Formula Errors Check → boolean:true
10. `d_003`：Professional Font Requirement
11. 對應 execution_path #1

**決策點**：r_001 和 r_003 作為硬性檢查門檻，確保不可能遺漏

---

## 模擬任務 4：Frontend Design — 設計作品集首頁

### 任務描述
使用者要求設計一個個人作品集的首頁，希望獨特且令人印象深刻。

### 原始 Skill 執行流程
1. 先選擇美學方向（例如：復古未來主義）
2. 選擇有個性的字型（避免 Inter, Roboto 等）
3. 定義 CSS 變數色彩系統，主導色+尖銳重點色
4. 建構不對稱佈局
5. 加入純 CSS 頁面載入動畫
6. 確認不使用老套配色和模板化設計

**決策點**：美學方向選擇——完全基於 LLM 判斷和「no design should be the same」的文字描述

### Skill-0 執行流程
1. `a_001`：Choose Aesthetic Direction（llm_inference, deterministic:false）
2. `a_002`：Select Typography（llm_inference）
3. `r_001`：Reject Generic Fonts → 驗證字型不在排除清單
4. `a_003`：Define Color System（compute）
5. `r_002`：Reject Cliché Color Schemes → 驗證非老套配色
6. `a_004`：Implement Layout（io_write）
7. `a_005`：Add CSS Animations（io_write）
8. `r_003`：Ensure Design Uniqueness → 與先前生成比對
9. `d_001`：Intentionality Over Convention
10. 對應 execution_path #1

**決策點**：r_001/r_002/r_003 將「避免事項」轉化為可驗證的規則門檻

---

## 模擬任務 5：MCP Builder — 建立天氣 API 的 MCP 伺服器

### 任務描述
使用者要求建立一個提供天氣查詢功能的 MCP 伺服器，使用 TypeScript。

### 原始 Skill 執行流程
1. **Phase 1**：研究 MCP 規範，確認 API 覆蓋需求
2. **Phase 2**：使用 Zod 定義輸入 schema，實作工具處理器（含 outputSchema、structuredContent、工具註解），async/await I/O
3. **Phase 3**：`npm run build` 驗證，用 MCP Inspector 測試，檢查 DRY
4. **Phase 4**：建立 10 個評估問題（XML qa_pair）

**決策點**：transport 選擇（stdio vs HTTP）——基於「if uncertain, prioritize API coverage」的文字指引

### Skill-0 執行流程
1. `a_001`：Research MCP Specs（io_read）
2. `r_001`：Choose Transport Type → classification:stdio（本地開發）
3. `r_002`：API Coverage vs Workflow Balance → 優先全面覆蓋
4. `a_002`：Define Input Schemas（io_write, validator: Zod）
5. `a_003`：Implement Tool Handlers（io_write, 含 annotations）
6. `d_002`：Async/Await for IO（principle）
7. `a_004`：Build and Verify（external_call: npm run build）
8. `r_003`：DRY Principle Check → boolean:true
9. `a_005`：Test with MCP Inspector（external_call）
10. `a_006`：Create Evaluation Questions（llm_inference, count:10, format:XML）
11. 對應 execution_path #1

**決策點**：r_001 將 transport 選擇結構化為 if-else 判斷；d_003 明確四階段流程

---

## 模擬任務 6：Internal Comms — 撰寫週五公司電子報

### 任務描述
使用者是內部溝通團隊成員，需要撰寫本週的公司電子報，包含新產品發布消息。

### 原始 Skill 執行流程
1. 識別「newsletter」關鍵字
2. 載入 `examples/company-newsletter.md` 指引
3. 依照模板格式撰寫電子報
4. 包含新產品發布相關內容

**決策點**：類型匹配——基於關鍵字搜索「company newsletter」

### Skill-0 執行流程
1. `a_001`：Identify Communication Type（llm_inference）→ 分類為 newsletter
2. `r_001`：Route to Correct Template → classification:company-newsletter.md
3. `r_002`：Check Type Match → boolean:true（模板存在）
4. `a_002`：Load Template Guidelines（io_read, template: company-newsletter.md）
5. `a_003`：Generate Communication Content（llm_inference）
6. `d_002`：Template-Driven Content（principle）
7. 對應 execution_path #1

**決策點**：r_001 將路由邏輯明確列出四個分支目標

---

## 模擬任務 7：Algorithmic Art — 建立噪聲場粒子藝術

### 任務描述
使用者要求建立一個基於 Perlin 噪聲場的粒子系統互動藝術作品。

### 原始 Skill 執行流程
1. **Phase 1**：創造美學運動名稱（如「Flow Harmonics」），撰寫 4-6 段描述
2. **Phase 2**：載入 viewer.html 模板，實作 p5.js 演算法，加入種子隨機性、互動控制、品牌元素
3. 確認相同種子產生相同輸出
4. 確認無外部依賴

**決策點**：演算法設計——完全由 LLM 創意驅動

### Skill-0 執行流程
1. `a_001`：Create Aesthetic Movement（llm_inference）
2. `a_002`：Load Viewer Template（io_read: templates/viewer.html）
3. `a_003`：Implement p5.js Algorithm（io_write, deterministic:false）
4. `r_001`：Verify Seed Reproducibility → boolean:true
5. `r_002`：Check Algorithm Ratio → 90% algo / 10% params
6. `r_003`：No External Dependencies → boolean:true
7. `a_004`：Add Interactive Controls（io_write）
8. `a_005`：Apply Anthropic Branding（transform）
9. `d_001`：Beauty in Process
10. 對應 execution_path #1

**決策點**：r_001/r_002/r_003 將隱含品質要求轉為可驗證門檻

---

## 模擬任務 8：Webapp Testing — 測試 React Todo App

### 任務描述
使用者有一個本地 React Todo 應用（npm run dev, port 5173），要求自動化測試新增/刪除/完成 todo 功能。

### 原始 Skill 執行流程
1. 判斷為「動態應用，無伺服器運行」
2. 使用 `with_server.py` 輔助啟動
3. Playwright 導航至 localhost:5173，等待 networkidle
4. 截圖偵察渲染狀態
5. 識別 CSS 選擇器
6. 執行測試動作（新增 todo、勾選完成、刪除）
7. 以 headless 模式執行
8. 關閉瀏覽器

**決策點**：靜態 vs 動態判斷——基於經驗性判斷

### Skill-0 執行流程
1. `r_001`：Determine App Type → classification:dynamic_no_server
2. `a_002`：Launch Server via Helper（external_call: with_server.py --server "npm run dev" --port 5173）
3. `a_003`：Navigate and Wait（external_call, wait: networkidle）
4. `r_002`：Wait Before DOM Inspection → boolean:true
5. `r_003`：Headless Mode Required → boolean:true
6. `a_004`：Inspect Rendered State（io_read：截圖）
7. `a_005`：Execute Test Actions（external_call：Playwright 測試）
8. `a_006`：Close Browser（state_change）
9. `d_002`：Recon Before Act
10. 對應 execution_path #2

**決策點**：r_001 的三元分類直接決定啟動路徑；r_002 防止過早 DOM 檢查

---

## 模擬任務 9：Brand Guidelines — 套用品牌風格至簡報

### 任務描述
使用者有一份未品牌化的簡報，需要套用 Anthropic 視覺規範。

### 原始 Skill 執行流程
1. 識別品牌化需求
2. 套用品牌色彩（#141413 深色、#faf9f5 淺色等）
3. 套用字型（Poppins 標題 24pt+、Lora 內文）
4. 檢查字型是否安裝，否則使用備用
5. 非文字形狀使用重點色循環（橘→藍→綠）
6. 使用 python-pptx RGBColor
7. 智慧背景感知調色

**決策點**：色彩選擇——基於背景明暗的隱含判斷

### Skill-0 執行流程
1. `a_004`：Detect Background and Adjust（compute：背景感知）
2. `a_001`：Apply Brand Colors（transform, immutable: 精確色碼）
3. `r_001`：Font Fallback Check → 檢查字型安裝狀態
4. `a_002`：Apply Brand Typography（transform, heading: Poppins/Arial）
5. `r_002`：Heading Size Minimum → 確認 ≥ 24pt
6. `a_003`：Cycle Accent Colors（compute, order: orange→blue→green）
7. `a_005`：Apply via python-pptx（io_write）
8. `d_001`：Precise Brand Matching
9. 對應 execution_path #1

**決策點**：所有色碼和字型規格作為 immutable_elements 硬編碼，消除偏差可能

---

## 模擬任務 10：PPTX Skill — 從零建立產品發布簡報

### 任務描述
使用者要求建立一份 15 頁的新產品發布簡報，包含產品特色、市場數據、時程規劃。

### 原始 Skill 執行流程
1. 判斷為「建立新簡報」
2. 使用 pptxgenjs 建立
3. 套用三明治結構（深色標題/結論 + 淺色內容）
4. 確保色彩主導（一色佔 60-70%）
5. 每張投影片加視覺元素
6. 禁止純文字佈局和標題裝飾線
7. 生成後轉為圖片
8. 視覺 QA 審查（假設有問題）
9. 修復並重新驗證，循環至無問題

**決策點**：QA 標準——「assume there are problems」的主觀指引

### Skill-0 執行流程
1. `r_001`：Determine Operation Mode → classification:create_new
2. `a_003`：Create Presentation with pptxgenjs（io_write）
3. `a_004`：Add Visual Elements（io_write, immutable: every_slide_needs_visual）
4. `r_002`：No Text-Only Slides → boolean:true
5. `r_003`：No Accent Lines Under Titles → boolean:true
6. `r_004`：Color Dominance Check → 60-70% 視覺權重
7. `a_005`：Convert to Images for QA（external_call）
8. `a_006`：Visual QA Inspection（llm_inference：subagent 審查）
9. `r_005`：QA Issues Found → 如無則更仔細審查（retry）
10. `a_007`：Fix and Re-verify（transform：循環修復）
11. `d_001`：Avoid Boring Slides
12. `d_002`：Sandwich Structure
13. `d_003`：Skeptical QA Approach
14. 對應 execution_path #1

**決策點**：r_002-r_005 將所有設計規範轉化為可驗證的規則門檻；r_005 的 retry 機制確保 QA 不會過於寬鬆
