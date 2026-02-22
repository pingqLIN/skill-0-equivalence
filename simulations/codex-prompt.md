You are executing 10 simulation tasks based on Skill-0 ternary decomposition (Action/Rule/Directive) JSON format. For each task, follow the execution_paths defined in the JSON strictly and report what steps you would take, what rules you evaluate, and what the expected output is.

Output format for each task: Task number, skill name, execution path followed, rules evaluated (with pass/fail), actions executed, and final result summary.

---

TASK 1: PDF — Extract tables from a financial report PDF
Skill-0 JSON execution_path: r_002 (Check PDF Exists) → r_001 (Determine Task Type→read) → r_003 (Check PDF Is Scanned→false) → a_002 (Extract Tables from PDF) → d_003 (Output Quality Assurance)
Simulate: A user provides "Q4-financial-report.pdf" and asks to extract all tables to Excel.

TASK 2: DOCX — Edit external contract with tracked changes
Skill-0 JSON execution_path: r_001 (Operation Mode→edit_existing) → d_004 (Read Docs Before Editing) → a_002 (Unpack DOCX) → r_002 (External Document→true) → a_004 (Edit XML) → a_006 (Insert Tracked Changes) → a_005 (Pack to DOCX) → d_001 (Minimal Precise Edits)
Simulate: A user receives a colleague's contract draft and needs to modify clause 3.2 payment terms with tracked changes.

TASK 3: XLSX — Build quarterly revenue forecast model
Skill-0 JSON execution_path: a_001 (Read data) → a_002 (Create spreadsheet) → a_003 (Insert Excel formulas) → a_004 (Apply financial formatting) → r_001 (No hardcoded values→pass) → r_003 (No data_only=True→pass) → a_005 (Recalculate) → a_006 (Verify output) → r_002 (Zero errors→pass) → d_003 (Professional fonts)
Simulate: Build a Q1-Q4 revenue forecast with assumptions in dedicated cells and SUM/GROWTH formulas.

TASK 4: Frontend Design — Design a portfolio homepage
Skill-0 JSON execution_path: a_001 (Choose Aesthetic→retro-futuristic) → a_002 (Select Typography) → r_001 (Reject Generic Fonts→pass) → a_003 (Define Color System) → r_002 (Reject Cliché Colors→pass) → a_004 (Implement Layout) → a_005 (Add CSS Animations) → r_003 (Ensure Uniqueness→pass) → d_001 (Intentionality)
Simulate: Design a personal portfolio homepage with a bold, distinctive aesthetic.

TASK 5: MCP Builder — Build a weather API MCP server
Skill-0 JSON execution_path: a_001 (Research specs) → r_001 (Transport→stdio) → r_002 (API coverage priority) → a_002 (Define schemas with Zod) → a_003 (Implement handlers) → d_002 (Async/Await) → a_004 (Build verify) → r_003 (DRY check→pass) → a_005 (Test with Inspector) → a_006 (Create 10 eval questions)
Simulate: Create a TypeScript MCP server with get_weather, get_forecast, get_alerts tools.

TASK 6: Internal Comms — Write a Friday company newsletter
Skill-0 JSON execution_path: a_001 (Identify type→newsletter) → r_001 (Route→company-newsletter.md) → r_002 (Type match→true) → a_002 (Load template) → a_003 (Generate content) → d_002 (Template-driven)
Simulate: Write this week's newsletter featuring a new product launch announcement.

TASK 7: Algorithmic Art — Create noise field particle art
Skill-0 JSON execution_path: a_001 (Create aesthetic movement) → a_002 (Load viewer template) → a_003 (Implement p5.js algorithm) → r_001 (Seed reproducibility→pass) → r_002 (Algorithm ratio 90/10→pass) → r_003 (No external deps→pass) → a_004 (Add controls) → a_005 (Apply branding) → d_001 (Beauty in process)
Simulate: Create an interactive Perlin noise particle system artwork.

TASK 8: Webapp Testing — Test a React Todo app
Skill-0 JSON execution_path: r_001 (App type→dynamic_no_server) → a_002 (Launch server via helper) → a_003 (Navigate, wait networkidle) → r_002 (Wait before DOM→pass) → r_003 (Headless→pass) → a_004 (Inspect state) → a_005 (Execute tests) → a_006 (Close browser) → d_002 (Recon before act)
Simulate: Automate testing add/complete/delete todo functionality on localhost:5173.

TASK 9: Brand Guidelines — Apply Anthropic branding to a presentation
Skill-0 JSON execution_path: a_004 (Detect background) → a_001 (Apply brand colors) → r_001 (Font fallback→installed) → a_002 (Apply typography Poppins/Lora) → r_002 (Heading ≥24pt→pass) → a_003 (Cycle accents orange→blue→green) → a_005 (Apply via python-pptx) → d_001 (Precise matching)
Simulate: Brand an unformatted 10-slide presentation with Anthropic visual identity.

TASK 10: PPTX — Create a product launch presentation from scratch
Skill-0 JSON execution_path: r_001 (Mode→create_new) → a_003 (Create with pptxgenjs) → a_004 (Add visuals) → r_002 (No text-only→pass) → r_003 (No accent lines→pass) → r_004 (Color dominance 60-70%→pass) → a_005 (Convert to images) → a_006 (Visual QA) → r_005 (Issues found→retry) → a_007 (Fix and re-verify) → d_001 (Avoid boring) → d_002 (Sandwich structure) → d_003 (Skeptical QA)
Simulate: Create a 15-slide product launch presentation with features, market data, and timeline.

---

For each task, provide:
1. Step-by-step execution trace following the Skill-0 path
2. Each rule evaluation with explicit pass/fail and reasoning
3. Each action with input/output description
4. Final deliverable description
5. Any deviation from the execution path and why
