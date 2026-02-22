# MCP Builder Skill (Original)

> Source: anthropics/skills/mcp-builder

## 功能描述
MCP (Model Context Protocol) 伺服器開發指南，涵蓋研究、實作、測試、評估四個階段。

## 核心能力

### Phase 1: 研究與規劃
- 平衡 API 覆蓋與工作流程工具
- 不確定時「優先全面 API 覆蓋」
- 檢閱 MCP 規範（modelcontextprotocol.io）
- 推薦技術棧：TypeScript + streamable HTTP（遠端）或 stdio（本地）

### Phase 2: 實作
- 使用 Zod (TypeScript) 或 Pydantic (Python) 做輸入 schema
- 定義 `outputSchema` 並使用 `structuredContent`
- 包含工具註解：`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`
- 對 I/O 使用 async/await，提供可操作的錯誤訊息

### Phase 3: 審查與測試
- 驗證 TypeScript 建置 `npm run build`
- 使用 MCP Inspector 測試：`npx @modelcontextprotocol/inspector`
- 檢查 DRY 原則、一致錯誤處理、完整型別覆蓋

### Phase 4: 評估
- 建立 10 個評估問題
- 獨立、唯讀、複雜、真實、可驗證、穩定
- 輸出為 XML `<qa_pair>` 元素
