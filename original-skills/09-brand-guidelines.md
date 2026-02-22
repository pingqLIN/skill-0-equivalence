# Brand Guidelines Skill (Original)

> Source: anthropics/skills/brand-guidelines

## 功能描述
Anthropic 品牌視覺規範應用工具，將品牌風格套用至各種成品。

## 核心能力

### 品牌色彩
- 深色：`#141413`
- 淺色：`#faf9f5`
- 中灰：`#b0aea5`
- 淺灰：`#e8e6dc`
- 重點橘：`#d97757`
- 重點藍：`#6a9bcc`
- 重點綠：`#788c5d`

### 字型
- 標題：Poppins（Arial 備用），24pt 以上
- 內文：Lora（Georgia 備用）

### 設計規則
- 智慧背景感知色彩選擇
- 重點色在橘、藍、綠之間循環（用於非文字形狀）
- 使用 `python-pptx` 的 `RGBColor` 類別
- 字型在未安裝時優雅降級

### 觸發關鍵字
branding, corporate identity, design standards, visual identity
