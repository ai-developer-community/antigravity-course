# 05: Antigravity Python SDK vs Google ADK vs `agy -p`

**Mental model:** Antigravity SDK is to Google ADK what the Claude Agent SDK is to LangGraph. You embed Google's built-in coding harness inside Python with native function tools, Pydantic `response_schema`, async `ask_user` approval handlers, and optional offline local models (`LiteRTAgentConfig` for Gemma 4 / `LocalOpenAIAgentConfig` for Ollama).

**Billing catch:** The Python SDK does **not** use your consumer Google AI Pro/Ultra subscription. It requires `GEMINI_API_KEY`, Vertex AI (`vertex=True`), or a free local model. For scripting on your Pro/Ultra plan, use `agy -p` or `/run-workflow`.

## Run [`pr_auditor.py`](pr_auditor.py)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-antigravity pydantic
export GEMINI_API_KEY="your_api_key_here"
python 05-python-sdk/pr_auditor.py
```

Or run in one line with `uv`:

```bash
uv run --with google-antigravity --with pydantic python 05-python-sdk/pr_auditor.py
```

## Headless CLI on your Pro/Ultra plan (permitted from Claude Code)

```bash
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```
