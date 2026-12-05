# Live Demo Runbook (On-Screen Prompts & Commands)

Copy-pasteable prompts and terminal commands in filming order for **The best Google Antigravity course in the world (100% FREE)** (35-50 min flagship course).

## Pre-flight (before hitting record)

```bash
git status
agy --version
agy models
export GEMINI_API_KEY="your_api_key_here"   # Only needed for Module 15 (Python SDK)
```

- Open `course-guide.html` in a second monitor or browser tab for diagrams and quick reference.
- Set global permission preset to **`Auto`** (`Settings -> General -> Global Permissions`).
- Add `localhost` under `Settings -> Browser -> Browser Actuation Rules`.
- Sign into YouTube once inside Antigravity's built-in browser side panel if filming the YouTube `/browser` demo.
- Start Thumbnail Studio locally in a separate terminal (and create a clean `demo-filming` branch so you can reset between takes):

```bash
cd ~/Code/github/owainlewis/thumbnail-studio
git checkout -B demo-filming main
uv run uvicorn server:app --port 8765
```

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

**Stack `/plan /grill-me` on Thumbnail Studio (Antigravity chat in `thumbnail-studio`):**
```text
/plan /grill-me Add a Light vs Dark YouTube feed preview toggle and a Duplicate Concept button to Thumbnail Studio
```

**Read-capable side question mid-task (Antigravity chat):**
```text
/btw Which style-guide QC checks does render.sh enforce before taking the Chrome screenshot?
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

**Built-in `/browser` on local Thumbnail Studio (`http://localhost:8765`, fastest, zero setup):**
```text
/browser Open http://localhost:8765. On the first thumbnail card, change the Text input to "FULL COURSE", click Re-render, wait for QC PASS and the updated preview, switch to the 320px Feed Card view to confirm 1-second readability, then click Save and verify the Saved filter shows the card.
```

**Built-in `/browser` no-API YouTube demo (sign into YouTube once inside Antigravity's side panel first):**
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

**1. Visual showstopper: Thumbnail Studio A/B copy sweep (0 tokens for rendering, parallel Flash visual critics):**
```text
/run-workflow Run workflows/ab_copy_sweep.py with concept_id="ag-split-screen"
```

**2. Visual showstopper: Generate 3 divergent thumbnail concepts in parallel + automated QC + visual critic loop:**
```text
/run-workflow Run workflows/generate_concepts.py with topic="Google Antigravity Full Course"
```

**3. Real backend proof: Triage 10 open GitHub issues in `owainlewis/machinist` in parallel on Flash:**
```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with repo="owainlewis/machinist" repo_dir="/Users/owainlewis/Code/github/owainlewis/machinist" limit=10
```

**4. Repeatable pre-PR diff audit (deterministic Python git discovery -> Flash per file -> conditional Pro verdict):**
```text
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="HEAD~1"
```

**5. Plan -> Implement -> 3-way Parallel Flash Review -> Fix loop (run on `thumbnail-studio` `demo-filming` branch):**
```text
/run-workflow Run /Users/owainlewis/Code/github/ai-developer-community/antigravity-course/03-dynamic-workflows/build_loop.py with task="Add a DELETE /api/thumbnails/{id} endpoint that removes non-saved concepts with pytest coverage"
```

---

## Module 12: Multi-Agent Architecture (`/swarm`, `/boost`, `/teamwork`, Cross-Project)

**`/swarm` 1: Cross-model build + verification on `thumbnail-studio` (`@verifier` pinned to Claude Opus 5.5):**
```text
/swarm Add two features to Thumbnail Studio on this branch: @backend-worker adds POST /api/thumbnails/{id}/duplicate with pytest tests, and @ui-worker adds a Light/Dark YouTube feed background toggle in static/index.html. Give each worker an isolated working copy, then run @verifier on Claude Opus 5.5 to audit both diffs and run pytest.
```

**`/swarm` 2: Read-only parallel audit of `antigravity-course` (Free on all plans):**
```text
/swarm Audit this repository before I film the course. Spawn 3 read-only workers: @docs-checker to verify every file path and command in COURSE.md and README.md, @code-checker to review 03-dynamic-workflows/ and 05-python-sdk/ for bugs, and @clarity-editor to flag anything confusing for a Claude Code developer. Cross-check findings on the board and return one ranked fix list.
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
Open a new thread in the sidebar in my machinist project to audit open TODOs and summarize them, using flash.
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

**Headless one-shot CLI on your Pro/Ultra quota (also how Thumbnail Studio generates concepts with zero API credits):**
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
