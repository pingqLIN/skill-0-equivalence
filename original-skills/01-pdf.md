# PDF Skill (Original)

> Source: anthropics/skills/pdf

## 功能描述
PDF 文件處理工具套件，支援讀取、建立、合併、分割、加密、表單填寫等完整 PDF 操作。

## 核心能力

### 讀取與擷取
- 使用 `pdfplumber` 或 `pypdf` 擷取文字
- 將表格擷取為 DataFrame/Excel
- 使用 `pdfimages` 擷取圖片
- 使用 `pytesseract` OCR 掃描 PDF

### 文件操作
- 合併多個 PDF
- 分割 PDF 為個別頁面
- 旋轉頁面
- 加入浮水印

### 建立新 PDF
- 使用 `reportlab` 建立（支援文字、圖片、多頁佈局）
- 使用 XML 標籤處理上/下標（`<sub>`, `<super>`）

### 安全性
- 密碼保護 PDF
- 解密受保護的 PDF

### 表單
- 填寫 PDF 表單（透過 FORMS.md 指引）

## 工作流程
1. 使用者提供 PDF 檔案
2. 識別任務類型（讀取/建立/操作/安全/表單）
3. 選擇適當工具
4. 執行操作並輸出結果
