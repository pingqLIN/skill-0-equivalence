# XLSX Skill (Original)

> Source: anthropics/skills/xlsx

## 功能描述
試算表建立、編輯與分析（.xlsx, .xlsm, .csv, .tsv），支援財務模型、公式、格式化。

## 核心能力

### 輸出要求
- 專業字型（Arial, Times New Roman）
- 所有 Excel 模型必須零公式錯誤
- 編輯時保留現有範本

### 財務模型標準
- 色彩編碼：藍=硬編碼輸入、黑=公式、綠=跨表連結、紅=外部連結
- 貨幣格式：`$#,##0`，零顯示為 `-`，負數用括號
- 所有假設隔離於專用儲存格，不硬編碼進公式

### 核心工作流程
1. 使用 **pandas** 進行資料分析
2. 使用 **openpyxl** 進行格式化/公式
3. 永遠使用 Excel 公式，非 Python 計算的硬編碼值
4. 執行 `scripts/recalc.py` 重新計算
5. 驗證輸出 JSON 無 `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` 錯誤

### 程式庫指引
- pandas：批量資料操作
- openpyxl：Excel 特定功能；避免 `data_only=True` 存檔（會永久破壞公式）
