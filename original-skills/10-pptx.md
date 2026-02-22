# PPTX Skill (Original)

> Source: anthropics/skills/pptx

## 功能描述
PowerPoint 簡報的完整操作——讀取、編輯或從零建立簡報。

## 核心能力

### 三種工作流程
| 任務 | 方法 |
|------|------|
| 讀取內容 | `python -m markitdown presentation.pptx` |
| 編輯現有 | 解壓 → 操作 → 重新打包 |
| 建立新簡報 | 使用 pptxgenjs |

### 設計哲學
- 避免無聊投影片
- 色彩「主導而非平等」——一個顏色佔 60-70% 視覺權重
- 「三明治」結構：深色標題/結論頁與淺色內容頁交替
- 每張投影片需要視覺元素：圖片、圖表、圖示或形狀
- 禁止純文字佈局
- 禁止標題下方的裝飾線（AI 生成的特徵）

### QA 流程
1. 生成 → 轉為圖片 → 檢查
2. 列出問題（「如果沒發現，更仔細地再看一次」）
3. 修復 → 重新驗證
4. 重複直到無問題

### 視覺 QA
- 使用 subagent 做全新審查
- 檢查重疊、文字溢出、對比度、間距問題

### 相依套件
markitdown[pptx], Pillow, pptxgenjs, LibreOffice, Poppler
