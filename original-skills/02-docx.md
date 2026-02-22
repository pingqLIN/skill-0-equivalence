# DOCX Skill (Original)

> Source: anthropics/skills/docx

## 功能描述
Word 文件的建立、編輯與分析，支援追蹤變更、註解與格式保留。

## 核心能力

### 三種操作模式
| 任務 | 方法 |
|------|------|
| 讀取內容 | `pandoc` 或解壓為原始 XML |
| 建立新文件 | `docx-js` JavaScript 庫 |
| 編輯現有文件 | 解壓 → 編輯 XML → 重新打包 |

### 建立文件規則
- 使用 `docx` npm 套件
- 明確設定頁面大小（預設 A4，US Letter = 12240×15840 DXA）
- 不使用 `\n`，改用獨立 Paragraph 元素
- 不使用 Unicode 項目符號，使用 `LevelFormat.BULLET`
- 表格需要雙寬度：`columnWidths` 陣列 + 逐格 `width`
- 使用 `WidthType.DXA`，不使用 `PERCENTAGE`
- 使用 `ShadingType.CLEAR`，不使用 SOLID

### 編輯現有文件
1. `python scripts/office/unpack.py document.docx unpacked/`
2. 直接編輯 XML
3. `python scripts/office/pack.py unpacked/ output.docx --original document.docx`

### 追蹤變更
- 使用 `<w:ins>` 和 `<w:del>` 標籤
- 包含 author/date 屬性
- 只標記實際變更的文字，非整句
