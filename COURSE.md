# The best Google Antigravity course in the world (100% FREE)

Companion guide for the video: **"Is Google Antigravity actually worth learning if you already use Claude Code, and how do you use all of it properly?"**

- Build real AI software and systems with coding agents: [aiengineer.co](https://aiengineer.co)
- Free AI developer community: [skool.com/ai-developer](https://www.skool.com/ai-developer)

---

## Course Map

1. [What Antigravity Is & The Two Layouts](#1-what-antigravity-is--the-two-layouts)
2. [Pricing & The Google Workspace Catch](#2-pricing--the-google-workspace-catch)
3. [Migrate Your Claude Code Setup in One Prompt](#3-migrate-your-claude-code-setup-in-one-prompt)
4. [Permissions & Terminal Sandbox (`sandbox-exec` vs Docker)](#4-permissions--terminal-sandbox)
5. [Models & Quota Control](#5-models--quota-control)
6. [Power-User Hotkeys (macOS)](#6-power-user-hotkeys-macos)
7. [Gemini Live Voice Mode](#7-gemini-live-voice-mode)
8. [Built-In Slash Commands, Planning, Orchestrator & Side Questions](#8-built-in-slash-commands-planning-orchestrator--side-questions)
9. [Browser Use: Built-In vs Live Chrome](#9-browser-use-built-in-vs-live-chrome)
10. [Review Pane, External Tools & MCP Apps](#10-review-pane-external-tools--mcp-apps)
11. [Dynamic Workflows (`/run-workflow`)](#11-dynamic-workflows-run-workflow)
12. [Multi-Agent Architecture: Swarm, Cross-Project Workers, Boost & Teamwork](#12-multi-agent-architecture)
13. [`AGENTS.md`, Rules, `/learn` & JSON Hooks](#13-agentsmd-rules-learn--json-hooks)
14. [Phone Access, Remote Agents, Sidecars & CLI (`agy`)](#14-phone-access-remote-agents-sidecars--cli-agy)
15. [Antigravity Python SDK vs Google ADK](#15-antigravity-python-sdk-vs-google-adk)
16. [The Honest Verdict: Antigravity vs Claude Code](#16-the-honest-verdict-antigravity-vs-claude-code)

---

## 1. What Antigravity Is & The Two Layouts

Google Antigravity is one shared agent runtime exposed across five surfaces. The four interactive surfaces share `~/.gemini/config/` (plugins, skills, rules, hooks, and MCP servers), while the Python SDK embeds the same runtime configured programmatically in Python.

```mermaid
flowchart LR
    Config["~/.gemini/config/ (Plugins, Skills, Rules, Hooks, MCP)"]
    App["Antigravity App (Desktop Command Center)"]
    CLI["Antigravity CLI (agy + headless -p)"]
    Ext["IDE Extensions (VS Code, JetBrains, Xcode, Zed)"]
    IDE["Antigravity IDE (Standalone Editor)"]
    SDK["Python SDK (google-antigravity, configured in code)"]

    Config --> App
    Config --> CLI
    Config --> Ext
    Config --> IDE
```

**Install first:** Install **Antigravity App** (the desktop command center used throughout this course; **Antigravity IDE** is the standalone editor) and the `agy` CLI so plugin import and headless commands work from Section 3 onward:

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

**Claude Code -> Antigravity quick mapping:**

| Claude Code | Antigravity | Key Difference |
|---|---|---|
| `~/.claude/` | `~/.gemini/config/` | Shared across App, CLI, IDE Extensions, and IDE |
| `.claude/` | `.agents/` | Project rules, skills, and hooks |
| `CLAUDE.md` | `AGENTS.md` / `GEMINI.md` | Repo `CLAUDE.md` is not auto-read; rules walk up only |
| `.claude/commands/` + `skills/` | `.agents/skills/*/SKILL.md` | Each skill becomes `/<skill-name>` automatically |
| `--dangerously-skip-permissions` | `Turbo` preset | Turns off terminal sandbox; use `Auto` instead |
| `claude -p` | `agy -p` | Headless CLI permitted on personal Pro/Ultra plans |

**Software Engineering vs Knowledge Work layout** (`Settings -> General -> Interface Layout`, personal accounts):
- Exact same agent, models, permissions, skills, and MCP servers under the covers.
- **Knowledge Work** hides Git worktrees, diff panes, and terminals for writing, ops, or non-technical clients. Switches live with zero restart.

---

## 2. Pricing & The Google Workspace Catch

| Account / Plan | Models Included | Quota Reset | Important Catch |
|---|---|---|---|
| **Free / Google AI Plus** | Gemini 4 Hydrogen | Weekly | Includes CLI, `/swarm`, `/run-workflow`, Automations |
| **Google AI Pro (Free/Student Trial)** | Gemini 4 Hydrogen | Limited | Trials do **not** include Neon, Carbon, or Claude |
| **Paid Google AI Pro / Ultra** | Gemini 4 Hydrogen, Neon, Carbon + **Claude Sonnet 5.5 & Opus 5.5** | Every 5 hours (up to weekly cap) | Personal `@gmail.com` only |
| **Google Workspace (`you@company.com`)** | Tiny Starter Quota only | Limited | Paid Workspace + Gemini does **not** include Pro/Ultra |
| **Pay As You Go (GCP) / Gemini Enterprise** | Frontier Gemini + Enterprise models | Per-token / seat license | Google Cloud Terms, telemetry always off |

**Fix for Workspace users:** Sign in with a personal `@gmail.com` on paid Pro/Ultra (turn off telemetry in `Settings -> Account`), connect Workspace via **Pay As You Go** on a GCP project, or use **Gemini Enterprise**.

---

## 3. Migrate Your Claude Code Setup in One Prompt

Run this inside any Antigravity chat:

```text
/migrate-agent-settings
```

- Scans `~/.claude.json`, `.mcp.json`, `~/.claude/skills/`, `~/.claude/commands/`, `~/.claude/agents/`, and `~/.claude/CLAUDE.md`.
- Never edits or deletes `~/.claude/`. Wraps everything into one reversible global plugin at `~/.gemini/config/plugins/migrated-settings/` (including workspace `.mcp.json` entries).
- For `~/.claude/plugins/`, run `agy plugin import claude` in the CLI.
- **Three catches to know:** Antigravity does **not** natively read repo-level `CLAUDE.md` (rename or mirror to `AGENTS.md`); migrated MCP plugins with `${VAR}` placeholders start **disabled** until you fill them in; and `~/.claude/settings.json` hooks/permissions (different schema) and legacy HTTP+SSE MCP servers are skipped intentionally (rules over 24 KB are flagged rather than silently truncated).

---

## 4. Permissions & Terminal Sandbox

> Set your global default once in **Settings (`Cmd + ,`) -> General -> Global Permissions -> Permission Preset -> `Auto`** so you do not have to think about it again.

| Preset | Terminal Sandbox | Shell Commands | File Access |
|---|---|---|---|
| **Request Review** | Off | Always ask | Workspace only |
| **Default** | On | Allowed in sandbox; ask outside | Workspace + temp dirs |
| **Auto (Recommended)** | **On** | Allowed in sandbox; safe reversible commands auto-approved outside | Workspace + temp dirs |
| **Turbo (Danger)** | **Off** | Unrestricted, no prompts (like `--dangerously-skip-permissions`) | **Full filesystem** |

```mermaid
flowchart TD
    Cmd["Agent runs shell command"] --> InBox{"Fits inside OS Terminal Sandbox?"}
    InBox -- "Yes (workspace + temp, no network)" --> RunSafe["Runs immediately (blocks ~/.ssh, .env, ~/.git-credentials)"]
    InBox -- "No (needs network, sensitive file, or host tool)" --> Mode{"Permission Preset"}
    Mode -- "Default" --> Ask["Pause and ask user"]
    Mode -- "Auto" --> Eval{"Safe and reversible?"}
    Eval -- "Yes" --> RunHost["Runs without prompting"]
    Eval -- "No (destructive / risky)" --> Ask
```

**`sandbox-exec` vs Docker:**
- On macOS, Antigravity uses native `sandbox-exec` (Seatbelt), Linux kernel namespaces, or Windows AppContainer: near-zero startup delay and native access to local toolchains (`git`, `uv`, `node`). Commands that need network or sensitive paths fall through to your permission preset check rather than silently breaking.
- Great for **local dev guardrails**, **not** multi-tenant production (shares host kernel, no cgroup resource limits, macOS-only). Use **Docker + seccomp/gVisor** or **microVMs** in production.
- **Pro tip:** Add `localhost` (without a port) under `Settings -> Browser -> Browser Actuation Rules` (controls where browser subagents may click and type; see Section 9) so local dev ports stop prompting separately.

---

## 5. Models & Quota Control

### Model tier translation: Gemini 4 vs Claude 5.5 vs OpenAI GPT-6

If you already know Claude or OpenAI model tiers, here is the one-glance translation so `Hydrogen`, `Neon`, and `Carbon` click immediately:

| Tier / Role | Google Antigravity (Gemini 4) | Anthropic Equivalent | OpenAI Equivalent | Workflow Tier |
|---|---|---|---|---|
| **Fast / cheap worker** | **Gemini 4 Hydrogen** *(All plans incl. Free)* | Claude Haiku 5.5 | GPT-6.1 Terra / GPT-6 Luna | `flash` |
| **Daily coding driver** | **Gemini 4 Neon** *(Paid Pro / Ultra)* | Claude Sonnet 5.5 / Opus 5.5 | GPT-6.2 Sol | `pro` (default) |
| **Deepest reasoning** | **Gemini 4 Carbon** *(Paid Pro / Ultra)* | Claude Opus 5.5 / Fable 5.2 | GPT-6.2 Astra | `pro` (max) |

I use **Gemini 4 Neon** for almost everything, but one of Antigravity's best features is that you are not locked into one model family. **Claude Sonnet 5.5 and Claude Opus 5.5 (thinking)** are included right inside the same paid Google AI Pro or Ultra plan alongside Gemini.

| Model | Best For | Thinking Levels / Notes | Plan Availability |
|---|---|---|---|
| **Gemini 4 Neon** *(default / `pro` tier)* | Daily coding driver: repo-level edits, refactoring, debugging, agent loops | `Low`, `Medium` (default), `High`, `Extra` (`xhigh`); up to 512K context | Paid Pro, Ultra, Enterprise |
| **Gemini 4 Hydrogen** *(`flash` tier)* | Fast everyday work, boilerplate, tests, scheduled automations, Orchestrator executor | `Low`, `Medium`, `High`, `Extra` | **All plans (including Free)** |
| **Gemini 4 Carbon** *(`pro` tier)* | Hardest multi-step architecture, deep math, or scientific reasoning (slowest) | `Low`, `Medium`, `High` | Paid Pro, Ultra, Enterprise |
| **Claude Sonnet 5.5 (thinking)** | Fast Anthropic alternative inside Antigravity; Orchestrator executor option | Thinking enabled | **Non-trial paid Pro**, Ultra, Enterprise |
| **Claude Opus 5.5 (thinking)** | Second opinions, hard architecture reviews, cross-model `/swarm` `@verifier` | Thinking enabled; Orchestrator planner option | **Non-trial paid Pro**, Ultra, Enterprise |
| **Orchestrator** | Pairs a frontier planner (Neon, Carbon, or Opus 5.5) with a fast executor (Hydrogen, Neon, or Sonnet 5.5) in one turn | Configurable under `Settings -> Models -> Orchestrator Settings` | Paid Pro, Ultra, Enterprise (Enterprise fixed to Carbon + Hydrogen) |
| **Nano Banana 2** *(built-in)* | UI mockups, hero images, and architecture diagrams (`generate_image`) | Auto-invoked when you ask for visuals (not in model picker) | Built-in |

**Quota rules worth knowing:**
- **Do not leave thinking on `Extra` (`xhigh`)** for routine edits: it thinks in loops and burns your 5-hour quota faster without better results. Leave Neon on `Medium` or `High` for day-to-day work.
- **Cross-model superpower:** Build with Gemini 4 Neon, then switch to **Claude Opus 5.5** (or pin `@verifier` to Opus 5.5 in `/swarm`) to get an independent audit from a different model family without paying for a second subscription.
- **View Usage panel:** Open from the model selector; highlights any model quota at 20% or below.
- **Workflow tiers vs model names:** Subagents and `/run-workflow` scripts use model-agnostic tier names (`flash_lite`, `flash`, `pro`, or `inherit`) rather than marketing names (`flash` maps to Hydrogen; `pro` maps to Neon/Carbon). Run `agy models` in the CLI to see exact `--model` strings.
- **Switch models mid-turn (`v2.35.2`):** The picker stays unlocked while a turn runs so you can pick a different model for your next `/btw` side question or follow-up.

---

## 6. Power-User Hotkeys (macOS)

Press **`Option + Cmd + /`** anytime to open the Shortcuts sheet.

| Shortcut | Action |
|---|---|
| `Cmd + ,` | Open Settings (active project if open, else Global) |
| `Option + Cmd + /` | Open Keyboard Shortcuts |
| `Cmd + K` | Full-text search across every past conversation |
| `Cmd + Shift + K` | Switch projects fast |
| `Cmd + P` / `Cmd + Shift + P` | Quick-open file / Command Palette |
| `Cmd + D` / `Cmd + Shift + D` | Split conversations side-by-side (Right / Down) |
| `Cmd + Shift + M` | Maximize side panel (floating composer stays at bottom) |
| `Cmd + J` | Toggle integrated terminal |
| `Cmd + L` / `C` (with selection) | Quote or Comment on diffs, web pages, and PDFs |
| `Cmd + E` (terminal selection) | Launch `/btw` side question from a terminal error |
| `Ctrl + M` / `Option + M` | Voice dictation / mute mic in live Voice mode |

CLI (`agy`) power keys: `Shift + Tab` (cycle modes), `Alt + J` (jump to subagent waiting for approval), `Ctrl + K` (approve in place), `Alt + S` (`/swarm board`).

---

## 7. Gemini Live Voice Mode

Click **Start Voice mode** (round sound-bar button in an empty message box), or press **`F6`** / run `/voice live` in the CLI.

- **Quiet while coding:** Confirms briefly and works silently unless you say *"Update me once a minute."*
- **Steer mid-run:** Interrupt by talking (*"Wait, check the tests first before editing"*).
- **Voice approvals with a safety floor:** Approve prompts out loud (*"Allow for this project"*). Destructive actions (`rm`, `sudo`, `git push --force`) still force an on-screen click, though you can deny them by voice.
- **Floating dock:** Switch threads while staying on the call. Ending saves a **Voice transcript** card and keeps tasks running.
- **Over SSH in CLI:** Run `agy mic-serve` on your local Mac and set `ANTIGRAVITY_MIC` on the remote host.
- **Limit:** Local conversations only (not available in Remote Control or cloud Remote Agents yet).

---

## 8. Built-In Slash Commands, Planning, Orchestrator & Side Questions

### Built-in Antigravity slash commands (walkthrough)
Type `/` in the App or CLI prompt box to browse every command (plus any custom `.agents/skills/*/SKILL.md` you add). You can also stack multiple slash commands in a single prompt, such as `/plan /grill-me`.

| Command | What it does | When to use it | Plan / Surface |
|---|---|---|---|
| **`/plan`** | Explores the repo first and writes a reviewable Plan artifact with a **Proceed** button before editing code | Non-trivial features or refactors where you want alignment before edits | All plans (App, CLI, IDE) |
| **`/grill-me`** | Interviews you one multi-choice card at a time with `(Recommended)` first to resolve ambiguity | Open-ended specs; stack with `/plan /grill-me` | All plans (App, CLI, IDE) |
| **`/btw`** | Opens a read-only fork of the thread with workspace read access; can promote to a full chat | Side questions mid-task without polluting context (stronger than Claude Code's tool-less `/btw`) | All plans (App, CLI, IDE) |
| **`/browser`** | Delegates UI testing, screenshots, and web actions to a dedicated Flash browser subagent | Testing `localhost` apps or no-API web workflows | All plans (App, CLI, IDE) |
| **`/run-workflow`** | Runs a Python orchestration script (`phase`, `parallel`, `pipeline`, JSON schemas) on Antigravity's bundled Python runtime | Repeatable multi-step loops, per-file PR audits, or build-review-fix pipelines | All plans (App, CLI) |
| **`/swarm`** | Spawns named parallel workers and a `@verifier` coordinating on a shared live message board | Broad tasks that split cleanly across files, packages, or investigation tracks | All plans (App, CLI) |
| **`/boost`** | Runs an on-demand multi-agent deep reasoning loop where improvement workers try to break prior attempts and re-run tests | Hard single-thread bugs, race conditions, algorithms, or tricky refactors | Paid plans (App, CLI, IDE) |
| **`/teamwork`** | Runs a scoping interview, then launches an autonomous milestone team (`Sentinel`, `Orchestrator`, `Critic`, `Auditor`) in `~/teamwork_projects/` | Long-horizon multi-hour or multi-day migrations and deep research | Paid plans (App, CLI, IDE) |
| **`/goal`** | Activates a stop hook so the agent cannot exit until deliverables pass real build and test checks | Overnight or long-running tasks where you want verified completion | All plans (App, CLI, IDE) |
| **`/schedule`** | Sets a one-shot timer or recurring cron wake-up inside the current conversation | Polling a long job or running a recurring check in-thread | All plans (App, CLI, IDE) |
| **`/automation`** | Interactive guide to set up a recurring background task managed in the Automations tab | Standing daily/weekly jobs (email digest, PR triage) outside a single thread | All plans (App) |
| **`/generative_ui`** | Builds an interactive sandboxed HTML/SVG diagram, chart, or explainer inline or in the side panel | Explaining architecture, visualizing data, or walking through a system | All plans (App) |
| **`/compact`** | Summarizes the conversation into a checkpoint to free up context window space | Long threads before starting the next implementation phase | All plans (App, CLI) |
| **`/learn`** | Reviews your corrections in the session and drafts `learning_proposal.md` before updating rules or skills | Turning a mistake or setup discovery into permanent repo memory | All plans (App, CLI, IDE) |
| **`/migrate-agent-settings`** | Wraps Claude Code/Cursor/Codex MCPs, skills, commands, and global rules into one reversible plugin | Day-one migration from Claude Code without modifying `~/.claude/` | All plans (App, CLI) |
| **`/plugin`** | Browse, install, enable, disable, or create plugins from the Marketplace | Adding OAuth integrations (Gmail, Linear, Figma) or packaging skills | All plans (App, CLI, IDE) |
| **`/antigravity-guide`** | Answers Antigravity usage and config questions directly from official docs | Looking up settings, flags, or customization syntax without leaving chat | All plans (App, CLI) |

Useful CLI-only utilities in `agy`: `/diff` (interactive diff + inline `C` comments), `/context` (token breakdown), `/resume` (reopen App or CLI threads), `/usage` (quota check), `/voice` (live voice or dictation), `/effort` (thinking level), and `/permissions`.

### Stack `/plan /grill-me` before coding
```text
/plan /grill-me Add rate limiting to our public API endpoints
```
Antigravity lets you stack multiple slash commands in one prompt. It reads the codebase first so it never asks anything the code can answer, interviews you one multi-choice card at a time with **(Recommended)** first, then produces a reviewable Plan artifact with a **Proceed** button.

### Orchestrator (Planner + Executor in One Turn)
Configure under `Settings -> Models -> Orchestrator Settings` (e.g. `Gemini 4 Neon` or `Claude Opus 5.5` as Planner + `Gemini 4 Hydrogen` as Executor):

```mermaid
sequenceDiagram
    participant User
    participant Planner as Planner (Neon / Opus 5.5)
    participant Executor as Executor (Hydrogen / Sonnet 5.5)

    User->>Planner: Task prompt
    Planner->>Planner: Read-only exploration and plan
    Planner->>Executor: Hand off concrete steps
    Executor->>Executor: Edit files, run builds and tests
    alt Verification fails twice
        Executor->>Planner: Return control with failure state
        Planner->>Executor: Repair plan and resume
    end
    Executor->>Planner: Report progress
    Planner->>User: Verified summary
```

### Side Questions (`/btw`) & Visual Explainers (`/generative_ui`)
- **`/btw`:** Forks conversation history into a read-only Side Question tab with workspace read access so quick lookups never pollute your main thread (unlike Claude Code's tool-less ephemeral `/btw`). Supports **Insert into main conversation** and **Promote to Conversation**.
- **`/generative_ui`:** Generates a single-file sandboxed interactive HTML/SVG diagram inline or in the side panel.

---

## 9. Browser Use: Built-In vs Live Chrome

**How Browser Use differs from APIs and Playwright scripts:**
- **Versus an official API:** Always use an API when one exists (for example, YouTube video descriptions have an API; **pinned comments do not**).
- **Versus Playwright scripts:** No brittle CSS selectors to maintain; a Gemini Flash browser agent adapts to minor UI changes live.
- **Built-in `/browser` vs Live Chrome MCP:** `/browser` is zero setup, fastest, and keeps its own persistent login profile, but cannot see your existing Chrome tabs or run Lighthouse/heap profiles. Live Chrome MCP attaches to your real Chrome window and unlocks full DevTools, but takes 30 seconds to wire up and must be delegated to a Flash subagent **without** `/browser`.

**When not to use either:** Skip browser automation whenever a REST/GraphQL API or CLI exists, when you only need static docs (`search_web` or `curl` is faster and cheaper), or when you need OS-level desktop control outside the browser and workspace files (not supported).

| Mode | Speed & Setup | Best For | Catch |
|---|---|---|---|
| **Built-in `/browser`** (App personal accounts `v2.30+`) | **Fastest**, zero setup, runs on dedicated **Gemini Flash** subagent in lean webview, parallel tabs, zero focus theft | Localhost app testing, parallel checks, signed-in sites after 1-time login (persistent profile) | Isolated profile (no Chrome cookie import; `/browser` never uses `chrome-devtools` MCP), no Lighthouse/DevTools profiling |
| **Live Chrome (`chrome-devtools-mcp --autoConnect`)** | 30-second setup (`02-browser-use/mcp_config.chrome.json` + 1 checkbox) | Existing logged-in Chrome tabs, Lighthouse audits, heap snapshots, `evaluate_script` | Do not prefix with `/browser`; ask a **Flash subagent** to use `chrome-devtools` MCP tools |

**Live Chrome setup** (config in [`02-browser-use/mcp_config.chrome.json`](02-browser-use/mcp_config.chrome.json)):
1. Open `chrome://inspect/#remote-debugging` in Chrome (`v144+`) and check **Allow remote debugging for this browser instance**.
2. Add to `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]
    }
  }
}
```

**Honest limit:** No OS-level computer use outside the browser and workspace files.

---

## 10. Review Pane, External Tools & MCP Apps

- **Review pane:** Switch between `Uncommitted`, `Branch`, `Agent Edits`, or single-turn diffs. Hover any diff line, click **`+`** to add inline PR comments (batched as a chip on your next message), and click **Commit** with an empty message box to auto-generate the commit message. (In CLI: `/diff` + `C`.)
- **Marketplace plugins:** One-click OAuth for Gmail, Google Docs, Sheets, Slides, Drive, Calendar, Linear, Figma, Cloudflare, etc. Sync automatically between App and CLI. Gmail pauses for human confirmation before sending.
- **MCP Apps (`v2.34.0+`):** MCP tools can render real interactive HTML UIs inline in chat (up to 800px), in the side panel (`aux_pane`), full-page (`global`), or as custom file viewers/editors for any extension (`file`). Scaffold one with `/mcp-app-development`.

---

## 11. Dynamic Workflows (`/run-workflow`)

Available on **all plans including Free**. Dynamic Workflows let you run Antigravity agents from a plain Python script: Python handles deterministic work like running `git` or `gh`, looping, filtering, and sorting, while `agent()` calls full Antigravity agents that return structured JSON on your existing plan with no API key or SDK setup. Think of it as a **saved `Makefile` for coding agents**.

Never run these scripts directly with `python3`: `/run-workflow` executes them on Antigravity's bundled Python runtime and injects `args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`.

### Why use it instead of chat, skills, or subagents

- **Repeatable:** Save the Python script once and every run executes the exact same steps, models, and checks instead of relying on how an agent interprets a prompt that day.
- **More reliable:** Python controls the list, loop, and JSON checks, so the agent cannot skip item 14 out of 20, drift off your rules, or forget to stop after 2 retries.
- **Saves money and quota:** On a 20-file audit or 20-issue GitHub triage, normal chat burns 20+ expensive main-model turns on a snowballing context window, and chat subagents still wake your main model repeatedly to read 20 prose essays. A Dynamic Workflow spends **0 tokens** on Python discovery, filtering, and sorting, runs cheap `flash` workers on tiny 1-item contexts, and makes **0 or 1** `pro` call only if something is flagged.

### Best practical use cases

- **Issue triage:** `gh issue list` -> parallel `flash` codebase check per issue -> sorted into obsolete, quick wins, and large work.
- **Pre-PR diff audit:** `git diff` -> parallel `flash` review per file -> conditional `pro` verdict only when flagged.
- **Open PR sweep:** `gh pr list` -> parallel `flash` diff review -> ranked merge readiness.
- **Build-review-fix loop:** Persistent `builder` + fresh parallel `flash` reviewers gated by `approved: true` and a hard retry cap.
- **Docs or dependency audit:** Glob docs or outdated packages -> parallel `flash` check against live code -> failures only.

**When not to use it:** Skip `/run-workflow` for normal 1-to-3 file edits (use chat), open-ended multi-agent discussion (use `/swarm`), tasks plain Python can solve without an LLM, or headless CI/cron jobs outside Antigravity (use `agy -p` or the Python SDK).

```mermaid
flowchart LR
    P1["1. Plan (research / inherit)"] --> P2["2. Implement (Builder)"]
    P2 --> R1["3a. Correctness (flash)"]
    P2 --> R2["3b. Security (flash)"]
    P2 --> R3["3c. Simplicity (flash)"]
    R1 --> Gate{"All approved?"}
    R2 --> Gate
    R3 --> Gate
    Gate -- "No (up to 2 fix rounds)" --> Fix["4. Builder fixes + re-tests"]
    Fix --> R1
    Fix --> R2
    Fix --> R3
    Gate -- "Yes" --> Done["Approved"]
```

Run the three ready-to-use workflows in this repo:
- [`03-dynamic-workflows/issue_triage.py`](03-dynamic-workflows/issue_triage.py): Fetch open GitHub issues via `gh` -> parallel Flash codebase investigation per issue -> ranked obsolete, small, medium, and large report
- [`03-dynamic-workflows/pr_audit.py`](03-dynamic-workflows/pr_audit.py): Deterministic Python git discovery + file filtering -> parallel Flash audit -> conditional Pro synthesis verdict (`base="main"` for working-tree edits or `base="main...HEAD"` for PR branches)
- [`03-dynamic-workflows/build_loop.py`](03-dynamic-workflows/build_loop.py): Plan -> Implement -> 3 parallel fresh Flash reviewers (fed deterministic Python diffs) -> up to 2 fix rounds with final verification

```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with limit=10
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
```

---

## 12. Multi-Agent Architecture

```mermaid
flowchart TD
    Start["What kind of job?"] --> Single{"One focused task?"}
    Single -- "Everyday feature/fix" --> Orch["Orchestrator (Pro+)"]
    Single -- "One hard bug / race condition" --> Boost["/boost (Paid)"]
    Single -- "Quick side lookup" --> Sub["Subagent or /btw (Free)"]
    Start --> Multi{"Multi-part task?"}
    Multi -- "Repeatable loop / N files" --> WF["/run-workflow Python (Free)"]
    Multi -- "Peers + @verifier on a board" --> Swarm["/swarm (Free)"]
    Multi -- "Multi-day migration" --> Team["/teamwork (Paid)"]
    Multi -- "Across separate repos" --> Conv["ConversationService API (Free)"]
```

### Quick guide: `/boost` vs `/swarm` vs `/teamwork` vs `/run-workflow`
- **`/boost` (Paid, App/CLI/IDE):** For when the problem is **hard** rather than broad (race conditions, subtle bugs, tricky algorithms, tightly coupled refactors). Starts immediately; an orchestrator runs iterative implement, challenge, fix, and test-verification rounds where improvement workers actively try to break prior attempts.
- **`/swarm` (Free on all plans, App/CLI):** For when work is **broad** and workers need to talk to each other on a live message board across files, packages, or investigation tracks, with an optional cross-model `@verifier`.
- **`/run-workflow` (Free on all plans, App/CLI):** For when you already know the exact repeatable steps, loops, or N-item fan-out and want Python to enforce JSON gates at lower token cost.
- **`/teamwork` (Paid, App/CLI/IDE):** For **multi-hour or multi-day** campaigns (repo-scale migrations, simulations, deep research). Starts with a scoping interview, then runs specialized roles (`Sentinel`, `Project Orchestrator`, plus independent `Critic`, `Challenger`, and `Auditor` gates per milestone) in a dedicated `~/teamwork_projects/<project>` directory.
- **When not to use any of these:** For an everyday 1-to-3 file feature or bug fix, stick to normal chat or Orchestrator.

### Swarm (`/swarm`) + Cross-Model Verification

Swarm turns your current thread into a **Coordinator** that splits a task across named parallel workers, a dedicated `@verifier`, and a `@monitor` watchdog, all talking publicly on one shared message board.

```mermaid
flowchart LR
    Coord["Coordinator (Your Thread)"]
    Board["Shared Message Board (@mentions)"]
    W1["@api-worker (Neon)"]
    W2["@ui-worker (Neon)"]
    Ver["@verifier (Claude Opus 5.5)"]
    Mon["@monitor (Stall Watchdog)"]

    Coord -- "public briefs" --> Board
    Board <--> W1
    Board <--> W2
    Board <--> Ver
    Mon -. "wakes only if stalled" .-> Board
    Ver -- "diff audit + tests" --> Coord
```

**How it works under the covers:**
- **Available on all plans, including Free** (both App and CLI).
- **Idle workers sleep at zero token cost:** Waiting workers or a waiting coordinator consume nothing until another member `@mentions` them on the board.
- **Isolated working copies:** When multiple workers edit or build at the same time, the coordinator can give each worker its own isolated working copy so edits do not collide.
- **Visual inspection:** Open the **Swarm** side panel for **Board** (live Slack-style feed), **Members** (click any worker to message it directly), and **Graph** (animated step-by-step replay of who messaged whom). In the CLI, press `Alt + S` or run `/swarm board` for the full-screen TUI board.
- **Cross-model superpower:** Pin `@verifier` to a different model family so Claude Opus 5.5 audits Gemini 4 Neon's diffs before you ever look at them.

**Two copy-paste Swarm demos:**

```text
# 1. Cross-model implementation and verification
/swarm Add tests for module A and module B. Give each module its own worker, run @verifier on Claude Opus 5.5 to audit both diffs for edge cases, and run the full test suite.

# 2. Parallel read-only codebase investigation
/swarm Find why our app startup is slow. Spawn three read-only investigators for imports, config loading, and database init, cross-check findings on the board, and return a ranked fix list.
```

### Cross-Project Coordinator (Avoid the Mega-Project Trap)
Do **not** dump N unrelated repos into one Multi-Folder Project (it causes `AGENTS.md` rule bleed into the 20K budget, noisy worktrees across every repo, and wider permission blast radius). Reserve Multi-Folder Projects for 2 to 3 tightly coupled repos (e.g. frontend + backend).

```mermaid
flowchart LR
    Ops["operations (Chief of Staff Thread)"]
    Manifest["~/.gemini/config/skills.json (Shared Skills)"]
    P1["Project: airtime (own worktree + AGENTS.md)"]
    P2["Project: ytiq (own worktree + AGENTS.md)"]

    Manifest -. "shares selected skills" .-> P1
    Manifest -. "shares selected skills" .-> P2
    Ops -- "CreateConversation(projectId)" --> P1
    Ops -- "CreateConversation(projectId)" --> P2
```

- Keep **one Antigravity Project per repo**.
- Share reusable skills via [`04-multi-project-config/skills.json`](04-multi-project-config/skills.json) in `~/.gemini/config/skills.json`.
- Talk to one master thread and dispatch sidebar worker threads into other projects using Antigravity's built-in `conversations` skill (`ConversationService` API):
  ```text
  Open a new thread in the sidebar in my airtime project to audit open TODOs and summarize them, using flash.
  ```

---

## 13. `AGENTS.md`, Rules, `/learn` & JSON Hooks

- **Rules vs Skills vs Workflows:** **Rule** (`AGENTS.md`, `.agents/rules/*.md`) = always-on guardrail ("always use `zod`"). **Skill** (`SKILL.md`) = on-demand playbook loaded when relevant, automatically exposed as `/<skill-name>`. **Workflow** (`/run-workflow`) = deterministic Python code loop with JSON gates.
- **3 silent traps to avoid:**
  1. `.agents/rules/*.md` **must** start with YAML frontmatter (`trigger: always_on | model_decision | glob | manual`). Missing or camelCase triggers (`alwaysOn`) are silently dropped. (`AGENTS.md` uses no frontmatter.)
  2. Directory scanning is **one level deep**. Nested folders (`.agents/rules/security/keys.md`) are skipped unless registered in `.agents/rules.json` / `.agents/skills.json`. Rules walk **up** from CWD to repo root, never down into subdirectories (unlike Claude Code's lazy nested `CLAUDE.md` loading).
  3. Rules cap at **24 KB/file** and **20,000 tokens total** (auto-demoting large rules to pointers). Use `@[label](path)` to inline another file into a rule.
- **`/learn`:** Reviews your corrections in the session and drafts `learning_proposal.md` before updating `AGENTS.md` or creating a skill.
- **JSON Lifecycle Hooks (`.agents/hooks.json`):** Run shell scripts on `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, and `Stop` (e.g. auto-format after `edit_file`). **Three breaking differences from Claude Code hooks:** they live in `.agents/hooks.json` (not `settings.json`), match **snake_case** tool names (`run_command`, `edit_file`, not `Bash`/`Edit`), and control allow/deny via **JSON on stdout** (`{}` or `{"decision":"deny"}`) rather than exit code 2.
- **`/goal`:** Activates a goal stop hook so the agent cannot stop early until deliverables are verified against real build/test output.

---

## 14. Phone Access, Remote Agents, Sidecars & CLI (`agy`)

### Phone access & remote execution
- **Phone PWA:** Open `antigravity.google.com` on your phone -> **Share -> Add to Home Screen** (push notifications).
  - **Remote Control (Mac awake):** Drives your Mac's local repos (`Settings -> Application -> Enable Remote Control`, or CLI `/remote-control` / `agy remote-control start --name "my-mac"`).
  - **Remote Agents (Mac closed, Pro/Ultra):** Runs Neon in Google's cloud attached to GitHub repos and Drive files.
  - **Connect over SSH (`v2.33.0`):** Auto-installs on 64-bit **Linux** hosts (not macOS).
- **Sidecars (`~/.gemini/config/sidecars/<id>/sidecar.json`):** Managed background daemons that can trigger `agentapi new-conversation` from webhooks, file watchers, or cron schedules (the engine under Automations).

### Antigravity CLI (`agy`)
Official repo: [github.com/google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli)

```bash
# Install on macOS / Linux
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Launch interactive TUI
agy

# Headless mode (officially permitted from Claude Code or scripts on Pro/Ultra)
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```

- Runs the **exact same core agent engine** as the desktop App, syncing plugins, skills, and permissions bidirectionally.
- Supports **session handoff** between terminal and GUI (`/resume` -> **Other** tab), SSH browser-loop sign-in, `/diff` with inline `C` comments, `/context`, `/swarm board` (`Alt + S`), and multi-agent ergonomics (`Alt + J` teleport to waiting subagent, `Ctrl + K` approve in place).

---

## 15. Antigravity Python SDK vs Google ADK

> **Antigravity SDK is to Google ADK what the Claude Agent SDK is to LangGraph.**

| Dimension | `agy -p` (CLI) | Antigravity Python SDK | Google ADK |
|---|---|---|---|
| **Auth** | Personal Pro/Ultra quota | `GEMINI_API_KEY`, Vertex AI, or **100% offline local models** (LiteRT Gemma 4 / Ollama) | `GEMINI_API_KEY` / Vertex AI |
| **Built-in coding harness** | Full | **Built-in coding tools** (files, shell, web, subagents) + `SKILL.md` + MCP | Build tools yourself |
| **Python integration** | Stdout text | Native Python tools, Pydantic `response_schema`, async `ask_user` approval callbacks | Full custom graph control |

**Billing catch & when to pick which:** The Python SDK does **not** use consumer Pro/Ultra subscriptions. Use **Python SDK** for headless CI/cron jobs, backend services, Pydantic outputs, or offline local models (`LiteRTAgentConfig` / `LocalOpenAIAgentConfig`). Use **`agy -p`** for quick local shell scripts or local web tools billed to your Pro/Ultra quota. Use **`/run-workflow`** for interactive multi-agent loops inside Antigravity. See [`05-python-sdk/pr_auditor.py`](05-python-sdk/pr_auditor.py) for a minimal read-only Pydantic auditor.

---

## 16. The Honest Verdict: Antigravity vs Claude Code

**Where Antigravity wins:**
- Gemini Live Voice mode (real two-way steering + voice approvals)
- Built-in parallel Flash `/browser` + 30-second live Chrome `--autoConnect`
- Free `/run-workflow` Python orchestration and free `/swarm` board
- Claude Sonnet 5.5 and Opus 5.5 included inside the same paid plan
- Cross-project sidebar worker threads via `ConversationService`

**Where it still falls short:**
- Google Workspace billing wall (needs personal `@gmail.com` for Pro/Ultra)
- No OS-level computer use outside browser and workspace
- SSH host support is 64-bit Linux only (no macOS host)
- `sandbox-exec` is local dev only, not multi-tenant production
- Python SDK is not covered by Pro/Ultra plans

**Bottom line:** You do not have to pick one. Use Antigravity as your multi-agent workbench for Voice, browser verification, and Python review loops, or stay in Claude Code and call `agy -p` whenever you want Gemini 4 Neon.
