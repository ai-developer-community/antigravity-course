# 03: Dynamic Workflows (`/run-workflow`)

## What it is

Dynamic Workflows let you run Antigravity agents from a plain Python script on Antigravity's bundled Python runtime. Python handles deterministic work like running `git` or `gh`, looping, filtering, and sorting; `agent()` calls full Antigravity agents that return structured JSON on your existing plan (including Free) with no API key or SDK setup.

Think of it as a saved `Makefile` for coding agents.

> Do not run these scripts directly with `python3`. Invoke them via `/run-workflow`, which executes the script on Antigravity's bundled Python runtime and injects `args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`.

## How is this different to prompts, skills, subagents, or normal scripts

- **Versus a prompt or skill:** Prompts and skills are markdown instructions the model follows probabilistically. On 20 items or a multi-round review loop, it can skip items, drift off your rules, or burn expensive tokens on plumbing. A workflow uses real Python `if`/`for` loops and JSON schemas so every run behaves the same way.
- **Versus subagents in normal chat:** On a 20-file audit or 20-issue triage, subagents return 20 prose essays back to your expensive main model, waking it up repeatedly to re-read a growing chat history. In a workflow, Python does discovery, filtering, and sorting at `0` tokens, fans out cheap `flash` workers on tiny 1-item contexts, and makes `0` `pro` calls if everything passes (or `1` `pro` call on only the flagged JSON items).
- **Versus a normal Python script:** A standalone Python script calling an LLM API requires API keys, pay-per-token billing, and building your own tool loop. Inside `/run-workflow`, every `agent()` call already has Antigravity's full file, terminal, and MCP tools on your existing plan.

In short, three wins: **repeatable**, **more reliable**, and **saves money and quota**.

## Clear use cases and examples

- **Issue triage:** Python fetches 25 open GitHub issues with `gh issue list`, fans out one read-only `flash` agent per issue against the codebase, and sorts results into already fixed, quick wins, and large work.
- **Pre-PR diff audit:** Python gets changed files with `git diff`, runs one `flash` reviewer per file in parallel, and only calls `pro` for a verdict if something is flagged.
- **Open PR sweep:** Python lists open PRs with `gh pr list`, reviews each diff on `flash` in parallel, and ranks which PRs are ready to merge.
- **Build-review-fix loop:** One persistent `builder` writes code while a Python `for` loop runs fresh parallel `flash` reviewers and sends blockers back until every reviewer returns `approved: true`.
- **Docs or dependency audit:** Python lists every markdown doc or outdated package, checks each against live code in parallel, and prints only failures.

## When to use vs when not to

- **Use it when:** You have a list of N items that each need codebase judgment, a repeatable team pipeline, or strict JSON gates and retry limits.
- **Do not use it when:** You are doing a normal 1-to-3 file edit (use chat), agents need to discuss an open-ended problem together (use `/swarm`), plain Python or grep can answer without an LLM (write a normal script), or the job must run outside Antigravity in CI or cron (use `agy -p` or the Python SDK).

## Included scripts

- [`issue_triage.py`](issue_triage.py): Fetches open GitHub issues via `gh`, fans out one read-only `flash` worker per issue against the local codebase, and sorts findings into ready-to-close, small, medium, and large effort buckets.
- [`pr_audit.py`](pr_audit.py): Uses Python to discover changed files and inline per-file diffs against `base` (`main` for working-tree edits, `main...HEAD` for committed PR branches), fans out one `flash` reviewer per file, and runs a conditional synthesis verdict when issues are flagged (`verdict_model` defaults to `"inherit"` so it runs on Free plans; pass `verdict_model="pro"` on paid plans).
- [`build_loop.py`](build_loop.py): Plan (read-only, inherits active model) -> Implement (persistent Builder) -> 3 parallel fresh `flash` reviewers (Correctness, Security, Simplicity) -> up to 2 fix rounds with final verification.

## Run from Antigravity App or CLI

```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with limit=10
/run-workflow Run 03-dynamic-workflows/pr_audit.py
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
```
