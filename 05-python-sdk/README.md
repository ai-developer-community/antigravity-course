# 05: Antigravity Python SDK vs `agy -p` vs `/run-workflow` vs Google ADK

## What it is

`google-antigravity` lets you embed Antigravity's coding agent harness directly inside any standalone Python application, CI job, or backend service, with native Python tools, Pydantic `response_schema`, async approval hooks, and optional local models (Gemma 4 via LiteRT or Ollama).

## Obvious comparisons where it is not obvious

- **SDK vs `/run-workflow`:** `/run-workflow` runs inside Antigravity on your consumer subscription (including Free) for interactive developer workflows. The Python SDK runs anywhere Python runs (GitHub Actions, cron, web servers) and does **not** use consumer Pro/Ultra subscriptions; it requires `GEMINI_API_KEY`, Vertex AI (`vertex=True`), or a free local model.
- **SDK vs `agy -p`:** `agy -p` is a one-line headless CLI call billed to your Pro/Ultra plan (and usable from Claude Code). The SDK gives you full Python control: Pydantic structured outputs, custom Python function tools, programmatic approval handlers, and offline local models.
- **Antigravity SDK vs Google ADK:** Google ADK is a general framework for building custom multi-agent graphs from scratch (like LangGraph). The Antigravity SDK is a batteries-included coding agent harness ready out of the box (like the Claude Agent SDK).

## Clear use cases and examples

- **CI/CD PR gate:** Run [`pr_auditor.py`](pr_auditor.py) in GitHub Actions to audit a diff read-only and fail the build on Pydantic-validated blockers.
- **Backend automation:** Embed a coding or triage agent inside an internal Slack bot, ticket router, or webhook worker with custom Python tools.
- **Offline or private repos:** Run a zero-cost local coding agent using `LiteRTAgentConfig` (Gemma 4) or `LocalOpenAIAgentConfig` (Ollama).

## When to use vs when not to

- **Use the Python SDK when:** Your agent must run headlessly in CI, cron, or a backend service, needs Pydantic outputs or custom Python tools, or must run offline on a local model.
- **Use `agy -p` instead when:** You want a quick terminal script or shell pipeline running on your existing Pro/Ultra quota with zero API billing.
- **Use `/run-workflow` instead when:** You are working interactively inside Antigravity and want free or subscription-billed parallel agent orchestration.

## Run [`pr_auditor.py`](pr_auditor.py)

One line with `uv` (recommended on macOS):

```bash
export GEMINI_API_KEY="your_api_key_here"
uv run --with google-antigravity --with pydantic python 05-python-sdk/pr_auditor.py
```

Or with standard `venv`:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-antigravity pydantic
export GEMINI_API_KEY="your_api_key_here"
python 05-python-sdk/pr_auditor.py
```

## Headless CLI on your Pro/Ultra plan (permitted from Claude Code)

```bash
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```
