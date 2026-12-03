# Live Demo Runbook (On-Screen Prompts & Commands)

Copy-pasteable prompts and terminal commands in filming order for **The best Google Antigravity course in the world (100% FREE)**.

## Pre-flight (before hitting record)

```bash
git status
agy --version
agy models
export GEMINI_API_KEY="your_api_key_here"   # Only needed for Module 15 (Python SDK)
```

- Set global permission preset to **`Auto`** (`Settings -> General -> Global Permissions`).
- Add `localhost` under `Settings -> Browser -> Browser Actuation Rules`.
- Sign into YouTube once inside Antigravity's built-in browser side panel if filming the `/browser` demo.

---

## Module 3: Migrate from Claude Code

**Antigravity chat:**
```text
/migrate-agent-settings
```

**Terminal (for `~/.claude/plugins/`):**
```bash
agy plugin import claude
```

---

## Module 8: Built-In Slash Commands, Planning, `/btw` & `/generative_ui`

**Stack `/plan /grill-me` (Antigravity chat):**
```text
/plan /grill-me Add rate limiting to our public API endpoints with per-IP quotas and clean 429 responses
```

**Read-capable side question mid-task (Antigravity chat):**
```text
/btw Which file in this repo configures the Chrome DevTools MCP server and what flags does it pass?
```

**Interactive visual explainer (Antigravity chat):**
```text
/generative_ui Build an interactive comparison diagram showing when to choose Orchestrator, /boost, /swarm, /teamwork, and /run-workflow in Google Antigravity
```

**Context checkpoint (Antigravity chat):**
```text
/compact Keep our architecture decisions and list the remaining implementation steps
```

---

## Module 9: Browser Use (Built-In vs Live Chrome)

**Built-in `/browser` (isolated profile, fastest):**
```text
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this exact comment, pin it, and verify the Pinned badge before moving to the next video:

Build real AI software and systems with coding agents: https://aiengineer.co
```

**Live Chrome via `chrome-devtools` MCP (uses your existing Chrome cookies/tabs; do not prefix with `/browser`):**
```text
Spawn a Flash subagent using the chrome-devtools MCP tools to inspect my currently open localhost tab, check the console for errors, and summarize any failed network requests.
```

---

## Module 11: Dynamic Workflows (`/run-workflow`)

**Audit recent changes against the previous commit (works even on a clean working tree):**
```text
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="HEAD~1"
```

**Audit uncommitted working-tree changes against `main`:**
```text
/run-workflow Run 03-dynamic-workflows/pr_audit.py
```

**Audit a committed PR branch against `main`:**
```text
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
```

**Plan -> Implement -> 3-way Parallel Flash Review -> Fix loop (run on a sample app repo or scratch branch):**
```text
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add email format validation to signup() and unit tests"
```

---

## Module 12: Multi-Agent Architecture (`/swarm`, `/boost`, `/teamwork`, Cross-Project)

**`/swarm` 1: Read-only parallel audit of this repo (Free on all plans):**
```text
/swarm Audit this repository before I film the course. Spawn 3 read-only workers: @docs-checker to verify every file path and command in COURSE.md and README.md, @code-checker to review 03-dynamic-workflows/ and 05-python-sdk/ for bugs, and @clarity-editor to flag anything confusing for a Claude Code developer. Cross-check findings on the board and return one ranked fix list.
```

**`/swarm` 2: Cross-model build + verification (`@verifier` pinned to Claude Opus 5.5, requires paid Pro/Ultra):**
```text
/swarm Add unit tests for module A and module B. Give each module its own worker in an isolated working copy, run @verifier on Claude Opus 5.5 to audit both diffs for edge cases, and run the full test suite.
```

**`/boost`: Deep reasoning for one hard bug or race condition (Paid plans):**
```text
/boost Investigate why concurrent cache writes trigger intermittent race conditions and implement a thread-safe fix with stress tests.
```

**`/teamwork`: Multi-milestone project or repo-scale migration (Paid plans):**
```text
/teamwork Migrate our REST API service from Express to Fastify with full TypeScript types, integration test coverage, and benchmark comparison.
```

**Cross-project sidebar worker (`ConversationService`):**
```text
Open a new thread in the sidebar in my <other-project> to audit open TODOs and summarize them, using flash.
```

---

## Module 13: Rules, `/learn`, `/goal` & `/schedule`

**Turn session corrections into permanent rules or skills:**
```text
/learn Review the corrections I gave you in this session and draft a learning proposal for AGENTS.md
```

**Enforce verified completion before stopping:**
```text
/goal Refactor the config parser, update all unit tests, and do not stop until the full test suite and linter pass with zero warnings
```

**Recurring in-thread schedule:**
```text
/schedule "0 9 * * 1-5" Run git fetch, list stale local branches, and summarize open PRs
```

---

## Module 14: Phone Remote Control & Headless CLI (`agy`)

**Headless one-shot CLI on your Pro/Ultra quota (also permitted from Claude Code):**
```bash
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```

**Start Remote Control for your phone PWA (`antigravity.google.com`):**
```bash
agy remote-control start --name "my-mac"
```

---

## Module 15: Antigravity Python SDK

**One-line run with `uv` (recommended on macOS):**
```bash
uv run --with google-antigravity --with pydantic python 05-python-sdk/pr_auditor.py
```

**Standard `venv` run:**
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-antigravity pydantic
python 05-python-sdk/pr_auditor.py
```
