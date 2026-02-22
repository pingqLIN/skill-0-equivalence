# skill-0-equivalence

[中文版](README.zh-TW.md)

> Cross-model equivalence analysis of Skill-0 ternary decomposition format (Action / Rule / Directive)

## Overview

This project evaluates whether [Skill-0](https://github.com/pingqLIN/skill-0)'s ternary classification schema (Actions, Rules, Directives) can faithfully represent Anthropic's official [Claude Skills](https://github.com/anthropics/skills) — and whether different LLMs execute the same structured paths consistently.

## What's Inside

| Directory | Contents |
|-----------|----------|
| `original-skills/` | Summaries of 10 Anthropic Skills (PDF, DOCX, XLSX, Frontend Design, MCP Builder, Internal Comms, Algorithmic Art, Webapp Testing, Brand Guidelines, PPTX) |
| `converted/` | 10 Skill-0 ternary decomposition JSON files (schema v2.1.0) |
| `simulations/` | Simulation task definitions, execution traces, and GPT-5-Codex output |
| `equivalence-report.md` | Original equivalence report (Original Skill vs Skill-0) |
| `equivalence-report-plus.md` | PLUS report (Claude Opus 4.6 vs GPT-5-Codex cross-model comparison) |

## Key Findings

| Metric | Result |
|--------|--------|
| Original Skill vs Skill-0 equivalence | **95.8%** |
| Claude Opus 4.6 vs GPT-5-Codex (same Skill-0 paths) | **97.6%** |
| Three-way consistency | **96.7%** |
| Execution path compliance (both models) | **100%** (87/87 steps) |
| Rule evaluation agreement | **100%** (33/33 rules) |

## Methodology

1. **Select** 10 diverse skills from `anthropics/skills` (document processing, creative design, dev tools, enterprise comms)
2. **Convert** each to Skill-0 ternary JSON with Actions, Rules, Directives, and execution_paths
3. **Simulate** realistic tasks using both Claude Opus 4.6 and GPT-5-Codex
4. **Compare** path compliance, rule evaluation, and output equivalence

## Orchestration

Cross-model execution was orchestrated via [terminal-bridge-v2](https://github.com/pingqLIN/terminal-bridge-v2) (tb2), with GPT-5-Codex called through the OpenAI Responses API.

```
Claude Opus 4.6 (orchestrator)
  └→ terminal-bridge-v2 MCP Server (:3189)
  └→ OpenAI Responses API → gpt-5-codex
      └→ 1,457 input + 4,559 output = 6,016 tokens
```

## Related Projects

- [skill-0](https://github.com/pingqLIN/skill-0) — Ternary decomposition framework for Claude Skills and MCP Tools
- [terminal-bridge-v2](https://github.com/pingqLIN/terminal-bridge-v2) — Universal CLI LLM remote control + monitoring
- [anthropics/skills](https://github.com/anthropics/skills) — Official Anthropic Skills repository

## License

[MIT License](https://opensource.org/licenses/MIT)

## AI-Assisted Development

This project was developed with AI assistance.

| Model | Role |
|-------|------|
| Claude Opus 4.6 | Primary analysis, Skill-0 conversion, report generation |
| GPT-5-Codex | Cross-model simulation execution |

> **Disclaimer:** While the author has made every effort to review and validate the AI-generated content, no guarantee can be made regarding its correctness, completeness, or fitness for any particular purpose. Use at your own risk.
