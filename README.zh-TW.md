# skill-0-equivalence

> Skill-0 三元分類格式（Action / Rule / Directive）的跨模型等價性分析

## 概述

本專案評估 [Skill-0](https://github.com/pingqLIN/skill-0) 的三元分類 schema（Actions、Rules、Directives）能否忠實表示 Anthropic 官方 [Claude Skills](https://github.com/anthropics/skills)，以及不同 LLM 是否能一致地執行相同的結構化路徑。

## 專案內容

| 目錄 | 說明 |
|------|------|
| `original-skills/` | 10 個 Anthropic Skill 的摘要（PDF、DOCX、XLSX、Frontend Design、MCP Builder、Internal Comms、Algorithmic Art、Webapp Testing、Brand Guidelines、PPTX） |
| `converted/` | 10 個 Skill-0 三元分類 JSON 檔案（schema v2.1.0） |
| `simulations/` | 模擬任務定義、執行追蹤記錄、GPT-5-Codex 輸出 |
| `equivalence-report.md` | 第一份等價性報告（原始 Skill vs Skill-0） |
| `equivalence-report-plus.md` | PLUS 報告（Claude Opus 4.6 vs GPT-5-Codex 跨模型比較） |

## 核心數據

| 指標 | 結果 |
|------|------|
| 原始 Skill vs Skill-0 等價率 | **95.8%** |
| Claude Opus 4.6 vs GPT-5-Codex（同 Skill-0 路徑） | **97.6%** |
| 三方一致性 | **96.7%** |
| 執行路徑遵循率（兩模型） | **100%**（87/87 步驟） |
| 規則評估一致率 | **100%**（33/33 規則） |

## 方法論

1. 從 `anthropics/skills` 選取 10 個多樣化 Skill（文件處理、創意設計、開發工具、企業溝通）
2. 轉換為 Skill-0 三元分類 JSON（含 Actions、Rules、Directives、execution_paths）
3. 以 Claude Opus 4.6 和 GPT-5-Codex 分別模擬真實任務
4. 比較路徑遵循、規則評估、產出等價性

## 協調架構

跨模型執行透過 [terminal-bridge-v2](https://github.com/pingqLIN/terminal-bridge-v2)（tb2）協調，GPT-5-Codex 經由 OpenAI Responses API 呼叫。

```
Claude Opus 4.6（主控）
  └→ terminal-bridge-v2 MCP Server (:3189)
  └→ OpenAI Responses API → gpt-5-codex
      └→ 1,457 input + 4,559 output = 6,016 tokens
```

## 相關專案

- [skill-0](https://github.com/pingqLIN/skill-0) — Claude Skills 與 MCP Tools 的三元分類分解框架
- [terminal-bridge-v2](https://github.com/pingqLIN/terminal-bridge-v2) — 通用 CLI LLM 遠端控制 + 監控
- [anthropics/skills](https://github.com/anthropics/skills) — Anthropic 官方 Skills 倉庫

## 授權

[MIT License](https://opensource.org/licenses/MIT)

## AI 輔助開發

本專案使用 AI 輔助開發。

| 模型 | 角色 |
|------|------|
| Claude Opus 4.6 | 主要分析、Skill-0 轉換、報告撰寫 |
| GPT-5-Codex | 跨模型模擬任務執行 |

> **免責聲明：** 雖然作者已盡力審查與驗證 AI 生成的內容，但無法保證其正確性、完整性或適用於任何特定目的。使用風險自負。
