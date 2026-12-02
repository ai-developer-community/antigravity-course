# The Complete Google Antigravity Course (FREE)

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
8. [Planning, Orchestrator & Side Questions](#8-planning-orchestrator--side-questions)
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

Google Antigravity is one shared agent runtime exposed across five surfaces that share the same `~/.gemini/config/` plugins, skills, rules, hooks, and MCP servers.

```mermaid
flowchart LR
    Config["~/.gemini/config/ (Plugins, Skills, Rules, Hooks, MCP)"]
    App["Antigravity App (Desktop Command Center)"]
    CLI["Antigravity CLI (agy + headless -p)"]
    Ext["IDE Extensions (VS Code, JetBrains, Xcode, Zed)"]
    IDE["Antigravity IDE (Standalone Editor)"]
    SDK["Python SDK (google-antigravity)"]

    Config --> App
    Config --> CLI
    Config --> Ext
    Config --> IDE
    Config --> SDK
```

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
- Never edits or deletes `~/.claude/`. Wraps everything into one reversible plugin at `~/.gemini/config/plugins/migrated-settings/`.
- For `~/.claude/plugins/`, run `agy plugin import claude` in the CLI.
- **Skipped intentionally:** `~/.claude/settings.json` hooks/permissions (different schema), legacy HTTP+SSE MCP servers, and `CLAUDE.md` files over 24 KB.

---

## 4. Permissions & Terminal Sandbox

> Set your global default once in **Settings (`Cmd + ,`) -> General -> Global Permissions -> Permission Preset -> `Auto`** so you do not have to think about it again.

| Preset | Terminal Sandbox | Shell Commands | File Access |
|---|---|---|---|
| **Request Review** | Off | Always ask | Workspace only |
| **Default** | On | Allowed in sandbox; ask outside | Workspace + temp dirs |
| **Auto (Recommended)** | **On** | Allowed in sandbox; safe reversible commands auto-approved outside | Workspace + temp dirs |
| **Turbo (Danger)** | **Off** | Unrestricted, no prompts | **Full filesystem** |

```mermaid
flowchart TD
    Cmd["Agent runs shell command"] --> InBox{"Fits inside OS Terminal Sandbox?"}
    InBox -- "Yes (workspace + temp, no network)" --> RunSafe["Runs immediately (blocks ~/.ssh, .env, ~/.git-credentials)"]
    InBox -- "No (needs network or host tool)" --> Mode{"Permission Preset"}
    Mode -- "Default" --> Ask["Pause and ask user"]
    Mode -- "Auto" --> Eval{"Safe and reversible?"}
    Eval -- "Yes" --> RunHost["Runs without prompting"]
    Eval -- "No (destructive / risky)" --> Ask
```

**`sandbox-exec` vs Docker:**
- On macOS, Antigravity uses native `sandbox-exec` (Seatbelt), Linux kernel namespaces, or Windows AppContainer: near-zero startup delay and native access to local toolchains (`git`, `uv`, `node`).
- Great for **local dev guardrails**, **not** multi-tenant production (shares host kernel, no cgroup resource limits, macOS-only). Use **Docker + seccomp/gVisor** or **microVMs** in production.
- **Pro tip:** Add `localhost` (without a port) under `Settings -> Browser -> Browser Actuation Rules` so local dev ports stop prompting separately.

---

## 5. Models & Quota Control

I use **Gemini 4 Neon** for almost everything, but one of Antigravity's best features is that you are not locked into one model family. **Claude Sonnet 5.5 and Claude Opus 5.5 (thinking)** are included right inside the same paid Google AI Pro or Ultra plan alongside Gemini.

| Model | Best For | Thinking Levels / Notes | Plan Availability |
|---|---|---|---|
| **Gemini 4 Neon** *(default)* | Daily coding driver: repo-level edits, refactoring, debugging, agent loops | `Low`, `Medium` (default), `High`, `Extra` (`xhigh`); up to 512K context | Paid Pro, Ultra, Enterprise |
| **Gemini 4 Hydrogen** | Fast everyday work, boilerplate, tests, scheduled automations, Orchestrator executor | `Low`, `Medium`, `High`, `Extra` | **All plans (including Free)** |
| **Gemini 4 Carbon** | Hardest multi-step architecture, deep math, or scientific reasoning (slowest) | `Low`, `Medium`, `High` | Paid Pro, Ultra, Enterprise |
| **Claude Sonnet 5.5 (thinking)** | Fast Anthropic alternative inside Antigravity; Orchestrator executor option | Thinking enabled | **Non-trial paid Pro**, Ultra, Enterprise |
| **Claude Opus 5.5 (thinking)** | Second opinions, hard architecture reviews, cross-model `/swarm` `@verifier` | Thinking enabled; Orchestrator planner option | **Non-trial paid Pro**, Ultra, Enterprise |
| **Orchestrator** | Pairs a frontier planner (Neon, Carbon, or Opus 5.5) with a fast executor (Hydrogen, Neon, or Sonnet 5.5) in one turn | Configurable under `Settings -> Models -> Orchestrator Settings` | Paid Pro, Ultra, Enterprise (Enterprise fixed to Carbon + Hydrogen) |
| **Nano Banana 2** *(built-in)* | UI mockups, hero images, and architecture diagrams (`generate_image`) | Auto-invoked when you ask for visuals (not in model picker) | Built-in |

**Quota rules worth knowing:**
- **Do not leave thinking on `Extra` (`xhigh`)** for routine edits: it thinks in loops and burns your 5-hour quota faster without better results. Leave Neon on `Medium` or `High` for day-to-day work.
- **Cross-model superpower:** Build with Gemini 4 Neon, then switch to **Claude Opus 5.5** (or pin `@verifier` to Opus 5.5 in `/swarm`) to get an independent audit from a different model family without paying for a second subscription.
- **View Usage panel:** Open from the model selector; highlights any model quota at 20% or below.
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

## 8. Planning, Orchestrator & Side Questions

### Stack `/plan /grill-me` before coding
```text
/plan /grill-me Add rate limiting to our public API endpoints
```
Reads the codebase first so it never asks anything the code can answer, interviews you one multi-choice card at a time with **(Recommended)** first, then produces a reviewable Plan artifact with a **Proceed** button.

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
- **`/btw`:** Forks conversation history into a read-only Side Question tab with workspace read access so quick lookups never pollute your main thread. Supports **Insert into main conversation** and **Promote to Conversation**.
- **`/generative_ui`:** Generates a single-file sandboxed interactive HTML/SVG diagram inline or in the side panel.

---

## 9. Browser Use: Built-In vs Live Chrome

**Engineering rule of thumb:** Use an API when one exists (like YouTube descriptions via the YouTube Data API). Use browser automation for the last mile that has **no API**, like posting and pinning CTA comments across YouTube videos or testing live UI flows.

| Mode | Speed & Setup | Best For | Catch |
|---|---|---|---|
| **Built-in `/browser`** (App personal accounts `v2.30+`) | **Fastest**, zero setup, runs on dedicated **Gemini Flash** subagent in lean webview, parallel tabs, zero focus theft | Localhost app testing, parallel checks, signed-in sites after 1-time login (persistent profile) | Isolated profile (no Chrome cookie import), no Lighthouse/DevTools profiling |
| **Live Chrome (`chrome-devtools-mcp --autoConnect`)** | 30-second setup (`configs/mcp_config.chrome.json` + 1 checkbox) | Existing logged-in Chrome tabs, Lighthouse audits, heap snapshots, `evaluate_script` | Slower if driven by Neon High (delegate to a **Flash subagent**) |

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

Available on **all plans including Free**. Antigravity runs a real Python script on a bundled Python runtime with `phase()`, `parallel()`, `pipeline()`, persistent multi-turn agents, and JSON Schema outputs via `finish`.

```mermaid
flowchart LR
    P1["1. Plan (research / pro)"] --> P2["2. Implement (Builder)"]
    P2 --> R1["3a. Correctness (flash)"]
    P2 --> R2["3b. Security (flash)"]
    P2 --> R3["3c. Simplicity (flash)"]
    R1 --> Gate{"Any blockers?"}
    R2 --> Gate
    R3 --> Gate
    Gate -- "Yes" --> Fix["4. Builder fixes + re-tests"]
    Fix --> R1
    Gate -- "No" --> Done["Approved"]
```

Run the two ready-to-use workflows in this repo:
- [`03-dynamic-workflows/build_loop.py`](03-dynamic-workflows/build_loop.py): Plan -> Implement -> 3 parallel fresh Flash reviewers -> Fix loop
- [`03-dynamic-workflows/pr_audit.py`](03-dynamic-workflows/pr_audit.py): Parallel per-file diff audit on Flash

```text
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
/run-workflow Run 03-dynamic-workflows/pr_audit.py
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

- **Rule** = invariant ("always use `zod`"). **Skill** = multi-step procedure (`SKILL.md`, automatically becomes `/<skill-name>`).
- **3 silent traps to avoid:**
  1. `.agents/rules/*.md` **must** start with YAML frontmatter (`trigger: always_on | model_decision | glob | manual`). Missing or camelCase triggers (`alwaysOn`) are silently dropped. (`AGENTS.md` uses no frontmatter.)
  2. Directory scanning is **one level deep**. Nested folders (`.agents/rules/security/keys.md`) are skipped unless registered in `.agents/rules.json` / `.agents/skills.json`, and subfolders below workspace root are not auto-loaded.
  3. Rules cap at **24 KB/file** and **20,000 tokens total** (auto-demoting large rules to pointers). Use `@[label](path)` to inline another file into a rule.
- **`/learn`:** Reviews your corrections in the session and drafts `learning_proposal.md` before updating `AGENTS.md` or creating a skill.
- **JSON Lifecycle Hooks (`.agents/hooks.json`):** Run shell scripts on `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, and `Stop` (e.g. auto-format after `edit_file`).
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
| **Built-in coding harness** | Full | **13 built-in tools** (files, shell, web, subagents) + `SKILL.md` + MCP | Build tools yourself |
| **Python integration** | Stdout text | Native Python tools, Pydantic `response_schema`, async `ask_user` approval callbacks | Full custom graph control |

**Billing catch:** The Python SDK does **not** use consumer Pro/Ultra subscriptions. See [`05-python-sdk/pr_auditor.py`](05-python-sdk/pr_auditor.py) for a 35-line read-only Pydantic auditor.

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
