# Webapp Testing Skill (Original)

> Source: anthropics/skills/webapp-testing

## 功能描述
透過 Playwright 測試本地 Web 應用程式的工具包。

## 核心能力

### 輔助腳本
- `scripts/with_server.py`：處理伺服器生命週期，支援多個並行伺服器
- 使用前先執行 `--help` 查看用法
- 避免直接閱讀原始碼（檔案太大會佔用 context）

### 判斷流程
- **靜態 HTML** → 讀取檔案、識別選擇器、撰寫 Playwright 腳本
- **動態應用，無伺服器** → 使用 `with_server.py` 輔助
- **動態應用，伺服器運行中** → 先偵察（截圖/DOM），再行動

### 核心模式
1. 導航並等待 `networkidle`
2. 檢查渲染狀態
3. 識別選擇器
4. 執行動作

### 關鍵規則
- 動態應用在 `networkidle` 之前不要檢查 DOM
- 以 headless 模式啟動 Chromium
- 完成後關閉瀏覽器

### 腳本呼叫範例
```bash
python scripts/with_server.py --server "npm run dev" --port 5173 -- python your_automation.py
```
