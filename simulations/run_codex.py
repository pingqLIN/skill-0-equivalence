"""
透過 OpenAI Responses API 呼叫 gpt-5-codex 執行 Skill-0 模擬任務
"""
import openai
from pathlib import Path

client = openai.OpenAI()

prompt_path = Path(r"C:\Dev\Projects\skill-0 side\simulations\codex-prompt.md")
output_path = Path(r"C:\Dev\Projects\skill-0 side\simulations\codex-output.md")

prompt_text = prompt_path.read_text(encoding="utf-8")

print("Calling gpt-5-codex via Responses API...")
print(f"Prompt length: {len(prompt_text)} chars")

response = client.responses.create(
    model="gpt-5-codex",
    instructions="You are a precise execution engine. Follow Skill-0 ternary decomposition paths exactly. For each task, trace through every Action, Rule, and Directive in the specified execution_path order. Be thorough and structured.",
    input=prompt_text,
    max_output_tokens=16000
)

result = response.output_text
output_path.write_text(result, encoding="utf-8")

print(f"Model: {response.model}")
print(f"Usage: {response.usage.input_tokens} input + {response.usage.output_tokens} output = {response.usage.total_tokens} total")
print(f"Output written to: {output_path}")
print(f"Output length: {len(result)} chars")
