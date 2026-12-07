# The Best Antigravity Course in the World

Companion guide for the video: **"Is Google Antigravity actually worth learning if you already use Claude Code, and how do you use all of it properly?"**

- Build real AI software and systems with coding agents: [aiengineer.co](https://aiengineer.co)
- Free AI developer community: [skool.com/ai-developer](https://www.skool.com/ai-developer)
- Interactive browser guide: [course-guide.html](course-guide.html)
- Copy-paste live demo prompts: [demo.md](demo.md)

---

## YouTube Introduction (Read-Aloud, ~31s / 125 words)

> **First shot:** Full-screen `course-guide.html` 5-Step Course Roadmap, then cut to the Antigravity App.
>
> This video is a full course on Google Antigravity. By the end, you'll know how to set it up, build and test real apps, and decide whether it belongs in your workflow.
>
> If you use Claude Code or Codex, Antigravity is Google's coding agent for desktop and CLI, with Gemini 4 Neon and Claude models in one plan.
>
> We'll cover everything you need to know in five steps on one real project: starting with a thumbnail skill, turning it into a local app, testing it in the browser, scaling with swarms and Python workflows, and automating with rules and the CLI.
>
> I'll finish with an honest comparison against Claude Code. All of the resources are free in the description below. So, let's get into it.

---

## Course Roadmap (5 Progressive Steps)

| Step 1: Setup | Step 2: Plan & Control | Step 3: Build & Verify | Step 4: Scale (Multi-Agent) | Step 5: Automate & Verdict |
|---|---|---|---|---|
| [01. App, CLI & Layouts](#1-what-antigravity-is--the-two-layouts) | [06. Voice Dictation & Live Voice](#6-voice-dictation--gemini-live-voice-mode) | [09. Orchestrator & `/btw`](#9-orchestrator--btw-side-questions) | [12. Multi-Agent: `/swarm`, `/boost` & `/teamwork`](#12-multi-agent-architecture) | [14. `AGENTS.md`, Rules, `/learn` & Hooks](#14-agentsmd-rules-learn--json-hooks) |
| [02. Pricing & Workspace Catch](#2-pricing--the-google-workspace-catch) | [07. Planning, `@` Mentions & Slash Commands](#7-planning--mentions--slash-commands) | [10. Browser Use & Video Watching](#10-browser-use-built-in-vs-live-chrome) | [13. Dynamic Workflows (`/run-workflow`)](#13-dynamic-workflows-run-workflow) | [15. Automations, Phone Remote & CLI (`agy`)](#15-automations-phone-access-remote-agents--cli-agy) |
| [03. Models & Quota Control](#3-models--quota-control) | [08. Hotkeys, Worktrees & Mid-Run Queue](#8-hotkeys-worktrees--mid-run-steering) | [11. Review Pane & MCP Apps](#11-review-pane-external-tools--mcp-apps) | | [16. Python SDK vs ADK & Honest Verdict](#16-python-sdk-vs-google-adk--the-honest-verdict) |
| [04. Threads, Plugins & Claude Migration](#4-organize-threads-connect-plugins--migrate-claude-code) | | | | |
| [05. Permissions & Terminal Sandbox](#5-permissions--terminal-sandbox) | | | | |

---

# Step 1: Setup

## 1. What Antigravity Is & The Two Layouts

Google Antigravity is one shared agent runtime exposed across desktop App, CLI (`agy`), IDE extensions, Antigravity IDE, and a Python SDK. **This course focuses on Antigravity App (desktop) and Antigravity CLI (`agy`)** to keep things simple and focused. Both share `~/.gemini/config/` (plugins, skills, rules, hooks, custom agents, and MCP servers), while CLI stores its own permission rules separately in `~/.gemini/antigravity-cli/settings.json`.

```mermaid
flowchart LR
    Config["~/.gemini/config/ (Plugins, Skills, Rules, Hooks, MCP, Custom Agents)"]
    App["Antigravity App (Desktop Command Center, primary focus)"]
    CLI["Antigravity CLI (agy + headless -p, primary focus)"]
    Other["Also available: IDE Extensions & Antigravity IDE"]
    SDK["Python SDK (google-antigravity, configured in code)"]

    Config --> App
    Config --> CLI
    Config -.-> Other
```

**Install first:** Install **Antigravity App** (desktop command center) and the `agy` CLI so plugin import and headless commands work:

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

**Claude Code -> Antigravity quick mapping:**

| Claude Code | Antigravity | Key Difference |
|---|---|---|
| `~/.claude/` | `~/.gemini/config/` | Shared across App and CLI (CLI permissions live separately) |
| `.claude/` | `.agents/` | Project rules, skills, and hooks |
| `CLAUDE.md` | `AGENTS.md` / `GEMINI.md` | Repo `CLAUDE.md` is not auto-read; rules walk up only |
| `.claude/commands/` + `skills/` | `.agents/skills/*/SKILL.md` | Each skill becomes `/<skill-name>` automatically |
| `--dangerously-skip-permissions` | `Turbo` preset | Turns off terminal sandbox; use `Auto` instead |
| `claude -p` | `agy -p` | Headless CLI works on all plans incl. Free (Neon/Claude on Pro/Ultra) |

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

**Fix for Workspace users:** Sign in with a personal `@gmail.com` on paid Pro/Ultra (turn off telemetry in `Settings -> Account`), connect Workspace via **Pay As You Go** on a GCP project, or use **Gemini Enterprise**. If you already pay for a personal **Google AI Pro** subscription, Antigravity Pro is already included.

---

## 3. Models & Quota Control

### Model tier translation: Gemini 4 vs Claude 5.5 vs OpenAI GPT-6

If you already know Claude or OpenAI model tiers, here is the one-glance translation so `Hydrogen`, `Neon`, and `Carbon` click immediately:

| Tier / Role | Google Antigravity (Gemini 4) | Anthropic Equivalent | OpenAI Equivalent | Workflow Tier |
|---|---|---|---|---|
| **Fast / cheap worker** | **Gemini 4 Hydrogen** *(All plans incl. Free)* | Claude Haiku 5.5 | GPT-6 Luna | `flash` |
| **Daily coding driver** | **Gemini 4 Neon** *(Paid Pro / Ultra)* | Claude Sonnet 5.5 / Opus 5.5 | GPT-6.2 Sol | `pro` (default) |
| **Deepest reasoning** | **Gemini 4 Carbon** *(Paid Pro / Ultra)* | Claude Opus 5.5 / Fable 5.2 | GPT-6.2 Astra | `pro` (max) |

Use **Gemini 4 Neon** (`Medium` or `High`) for 99% of daily work. One of Antigravity's best features is that you are not locked into one model family: **Claude Sonnet 5.5 and Claude Opus 5.5** are included inside the exact same paid Google AI Pro or Ultra plan alongside Gemini 4.

| Model | Best For | Thinking Levels / Notes | Plan Availability |
|---|---|---|---|
| **Gemini 4 Neon** *(default / `pro` tier)* | Daily coding driver: repo-level edits, refactoring, debugging, agent loops | `Low`, `Medium` (default), `High`, `Extra` (`xhigh`); up to 512K context | Paid Pro, Ultra, Enterprise |
| **Gemini 4 Hydrogen** *(`flash` tier)* | Fast everyday work, boilerplate, tests, scheduled automations, Orchestrator executor | `Low`, `Medium`, `High`, `Extra` | **All plans (including Free)** |
| **Gemini 4 Carbon** *(`pro` tier)* | Hardest multi-step architecture, deep math, or scientific reasoning (slowest) | `Low`, `Medium`, `High` | Paid Pro, Ultra, Enterprise |
| **Claude Sonnet 5.5** | Fast Anthropic alternative inside Antigravity; Orchestrator executor option | `Low`, `Medium`, `High` (`Max` on Enterprise) | **Non-trial paid Pro**, Ultra, Enterprise (admin opt-in, per-token) |
| **Claude Opus 5.5** | Second opinions, hard architecture reviews, cross-model `/swarm` `@verifier` | `Low`, `Medium`, `High` (`Max` on Enterprise); Orchestrator planner option | **Non-trial paid Pro**, Ultra, Enterprise (admin opt-in, per-token) |
| **Orchestrator** | Pairs a frontier planner (Neon, Carbon, or Opus 5.5) with a fast executor (Hydrogen, Neon, or Sonnet 5.5) in one turn | Configurable under `Settings -> Models -> Orchestrator Settings` (local paid Pro/Ultra) | Paid Pro, Ultra, Enterprise (Enterprise fixed to Carbon High + Hydrogen High) |
| **Nano Banana 2** *(built-in)* | UI mockups, hero images, and architecture diagrams (`generate_image`) | Auto-invoked when you ask for visuals (not in model picker) | Built-in |

**Quota rules worth knowing:**
- **Do not leave thinking on `Extra` (`xhigh`)** for routine edits: it burns your 5-hour quota much faster, and in practice `Medium` or `High` on Neon is the sweet spot for day-to-day work.
- **Cross-model superpower:** Build with Gemini 4 Neon, then switch to **Claude Opus 5.5** (or pin `@verifier` to Opus 5.5 in `/swarm`) to get an independent audit from a different model family without paying for a second subscription.
- **View Usage panel:** Open from the model selector; highlights any model quota at 20% or below.
- **Workflow tiers vs model names:** `/run-workflow` (and Automations) use model-agnostic tiers (`inherit`, `flash_lite`, `flash`, `pro`), while custom subagents use `inherit`, `flash`, or `pro` (fast `flash` vs frontier `pro` tiers rather than hardcoded marketing names). Run `agy models` in the CLI to see exact `--model` strings.
- **Switch models mid-turn (`v2.35.2`):** The picker stays unlocked while a turn runs so you can pick a different model for your next `/btw` side question or follow-up.

---

## 4. Organize Threads, Connect Plugins & Migrate Claude Code

Do these four setup wins on day one before starting real work:

- **Switch sidebar to "Group by Status":** Once you have 5+ projects and dozens of chats, click **View Options** in the sidebar and change from *Group by Project* to **Group by Status**. Running, waiting-for-approval, and most recently active threads immediately float to the top so you stop hunting through folders.
- **Connect Marketplace plugins immediately:** Open **Customizations** and link your daily stack: Google Workspace (Gmail, Calendar, Drive, Docs) plus Linear, Figma, or Cloudflare. Plugins use one-click OAuth or guided credential setup and sync automatically between App and CLI (Gmail pauses for human confirmation before sending).
- **Keep long runs alive:** Under `Settings -> App`, enable **Keep computer awake** and **Run in background** so `/swarm`, `/goal`, and scheduled Automations keep running if your Mac idles.
- **Running project (start with a real Skill before building an app):** A real Antigravity skill is more than a saved prompt. It bundles instructions, references, deterministic scripts, and reusable assets in one folder under `~/.gemini/config/skills/<name>/` (or `.agents/skills/<name>/` per repo) and automatically exposes `/<name>` as a slash command:

```text
~/.gemini/config/skills/youtube-thumbnail/
├── SKILL.md               # Playbook + slash command (/youtube-thumbnail)
├── references/            # style-guide.md & inspiration-notes.md
├── scripts/               # render.sh (4K + 320px feed proof) & qc_layout.py (DOM + silhouette QC)
└── resources/             # 4K portrait cutouts, cutout-silhouettes.json, plates, verified logos
```

  Encoding every taste and layout correction (no mixed-case headlines, no off-brand yellow, `>= 145px` display font, zero logo-on-face overlap, 4K `<2MB` YouTube exports) turned generic V1 thumbnails into repeatable V13 4K exports. In Steps 2 through 5 we turn this exact skill into a local web app (**Thumbnail Studio**), verify its QC gate in `/browser`, scale it with `/swarm` and `/run-workflow`, and feed new lessons back with `/learn`.

- **Migrate your Claude Code setup in one prompt:**

```text
/migrate-agent-settings
```

- Scans `~/.claude.json`, `.mcp.json`, `~/.claude/skills/`, `~/.claude/commands/`, `~/.claude/agents/`, and `~/.claude/CLAUDE.md`.
- Never edits or deletes `~/.claude/`. Wraps everything into one reversible global plugin at `~/.gemini/config/plugins/migrated-settings/`.
- For `~/.claude/plugins/`, run `agy plugin import claude` in the CLI (imports enabled user-scope installs; project-scope plugins can be passed by path).
- **Three catches to know:** Antigravity does **not** natively read repo-level `CLAUDE.md` (rename or mirror to `AGENTS.md`); migrated MCP plugins with `${VAR}` placeholders start **disabled** until you fill them in; and `~/.claude/settings.json` hooks/permissions and legacy HTTP+SSE MCP servers are skipped intentionally.

---

## 5. Permissions & Terminal Sandbox

> Set your global default once in **Settings (`Cmd + ,`) -> General -> Global Permissions** (or **Permissions -> This Computer** when Remote Agents are enabled) -> **Permission Preset -> `Auto`** (personal accounts only; not available on business/enterprise or Remote Agents).

| Preset | Terminal Sandbox | Shell Commands | File Access |
|---|---|---|---|
| **Request Review** | Off | Always ask | Workspace only |
| **Default** | On | Allowed in sandbox; ask outside | Workspace + temp dirs |
| **Auto (Recommended)** | **On** | Allowed in sandbox; safe reversible commands auto-approved outside | Workspace + temp dirs; `v2.35+` also auto-approves safe outside-workspace reads/edits (protecting sensitive config dirs) |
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

**OS Sandbox vs Docker:**
- Uses native `sandbox-exec` (Seatbelt) on macOS, kernel namespaces on Linux, and AppContainer on Windows 11 (`24H2+`): near-zero startup delay and native access to local toolchains (`git`, `uv`, `node`).
- Great for **local dev guardrails**, **not** multi-tenant production (shares host kernel, no cgroup resource limits). Use **Docker + seccomp/gVisor** or **microVMs** in production.
- **Pro tip:** Add `localhost` (without a port) under `Settings -> Browser -> Browser Actuation Rules` so local dev ports stop prompting separately.

---

# Step 2: Plan & Control

## 6. Voice Dictation & Gemini Live Voice Mode

Antigravity has **two distinct voice features**; use the right one for your desk setup:

- **Voice Dictation (at your desk):** Click the mic icon (`Ctrl + M` in App, `F5` or `/record` in CLI) to stream cleaned-up speech-to-text directly into the prompt box. Built-in cleanup automatically strips fillers and self-corrections so you can read text replies and speak rapid feedback.
- **Gemini Live Voice Mode (hands-free two-way call):** Click **Start Voice mode** in the App (sound-bar button in an empty message box), or press **`F6`** / run `/voice live` in the CLI.
  - **Quiet while coding:** Confirms briefly and works silently unless you say *"Update me once a minute."* You can also mute your mic (`Option + M`) or mute agent audio once it starts working.
  - **Steer mid-run:** Interrupt by talking (*"Wait, check the tests first before editing"*). In the CLI, mid-speech interruption requires `/voice duplex on` with headphones.
  - **Voice approvals with a safety floor:** Approve prompts out loud (*"Allow for this project"*). Destructive actions (`rm`, `sudo`, `git push --force`) still force an on-screen click, though you can deny them by voice.
  - **Floating dock (App):** Switch threads while staying on the call. Ending saves a **Voice transcript** card and keeps tasks running.
  - **Over SSH in CLI:** Run `agy mic-serve` on your local Mac, forward it with `ssh -R 24713:127.0.0.1:4713 <host>`, and start the remote CLI with `ANTIGRAVITY_MIC=127.0.0.1:24713 agy`.
  - **Scope & limits:** Works in local and App SSH windows; unavailable in Remote Control, cloud Remote Agents, subagents/side questions, CLI print mode, and business/enterprise accounts.

**Example voice prompts:**
```text
# Voice Dictation (Ctrl + M): drops cleaned-up text into the prompt box
Inspect server.py and static/index.html and tell me the cleanest way to add a Light and Dark background toggle without external dependencies.

# Live Voice (Start Voice mode): two-way planning conversation
I want to add a Duplicate button and a Light versus Dark preview toggle. Ask me two quick questions about edge cases before we write a plan.
```

---

## 7. Planning, `@` Mentions & Slash Commands

### Stack `/plan /grill-me` before writing code
```text
/plan /grill-me Add rate limiting to our public API endpoints
```
Antigravity lets you stack multiple slash commands in one prompt. It reads the codebase first so it never asks anything the code can answer, interviews you one multi-choice card at a time with **(Recommended)** first (often surfacing tools or free local options you did not know existed), then produces a reviewable Plan artifact with a **Proceed** button.

### `@` Mentions & `+` Add Context
Type `@` in the prompt box (or click `+`) to fuzzy-attach **files**, **folders**, **past conversations**, **terminal sessions**, **rules**, **artifacts**, and **MCP servers/tools**. In the CLI, typing `@<subagent>` messages a running subagent directly.

### Built-in Antigravity slash commands (App & CLI)
Type `/` in the App or CLI prompt box to browse every built-in command plus any custom `.agents/skills/*/SKILL.md` you add.

| Command | What it does | When to use it | Plan / Surface (App & CLI) |
|---|---|---|---|
| **`/plan`** | Explores the repo first and writes a reviewable Plan artifact with a **Proceed** button before editing code | Non-trivial features or refactors where you want alignment before edits | All plans (App, CLI) |
| **`/grill-me`** | Interviews you one multi-choice card at a time with `(Recommended)` first to resolve ambiguity | Open-ended specs; stack with `/plan /grill-me` | All plans (App, CLI) |
| **`/btw`** | Opens a read-only-guided fork with workspace read access (multi-turn tabs, Insert, and Promote in App; single-turn card in CLI) | Side questions mid-task or checking `/swarm` status without polluting context | All plans (App, CLI) |
| **`/browser`** | Runs a Flash browser subagent (built-in side-panel browser on App personal accounts `v2.30+`; auto Chrome DevTools MCP in CLI & enterprise) | Testing `localhost` apps, watching video references, or no-API web workflows | All plans (App, CLI) |
| **`/run-workflow`** | Runs a Python orchestration script (`phase`, `parallel`, `pipeline`, JSON schemas) on Antigravity's bundled Python runtime | Repeatable multi-step loops, per-file PR audits, or issue triage | All plans (App, CLI) |
| **`/swarm`** | Spawns named parallel workers and a `@verifier` coordinating on a shared live message board *(Preview)* | Adversarial plan reviews or broad parallel tracks needing discussion | All plans (App, CLI) |
| **`/boost`** | Runs an on-demand multi-agent deep reasoning loop where improvement workers try to break prior attempts and re-run tests | Hard single-thread bugs, race conditions, algorithms, or tricky refactors | Paid plans (App, CLI) |
| **`/teamwork`** | Runs a scoping interview, then launches an autonomous milestone team (`Sentinel`, `Project Orchestrator`, `Critic`, `Success Auditor`) in `~/teamwork_projects/` | Long-horizon multi-hour or multi-day migrations and deep research | Paid plans (App, CLI) |
| **`/goal`** | Activates a goal stop hook that intercepts premature stops and prompts the agent to audit deliverables against real build/test output | Overnight or long-running tasks where you want verified completion | All plans (App, CLI) |
| **`/schedule`** | Sets a one-shot timer or recurring cron wake-up inside the current conversation | Polling a long job or running a recurring check in-thread | All plans (App, CLI) |
| **`/automation`** | Interactive guide to set up a recurring background task managed in the Automations tab | Standing daily/weekly jobs (email digest, PR triage) outside a single thread | All plans (App, Remote Agents) |
| **`/env-setup`** | Inspects attached repos in a cloud Remote Agent and writes `.agents/environment.json` (via PR) or `/home/antigravity/env-setup.sh` | Bootstrapping repeatable cloud Remote Agent environments | Paid Pro/Ultra (Remote Agents) |
| **`/generative_ui`** | Builds an interactive sandboxed HTML/SVG diagram, chart, or explainer inline or in the side panel | Explaining architecture, visualizing data, or walking through a system | All plans (App) |
| **`/compact`** | Summarizes the conversation into a checkpoint to free up context window space | Long threads before starting the next implementation phase | All plans (App, CLI) |
| **`/learn`** | Reviews your corrections in the session and drafts `learning_proposal.md` before updating rules or skills | Turning a mistake or setup discovery into permanent repo memory | All plans (App, CLI) |
| **`/migrate-agent-settings`** | Wraps Claude Code/Cursor/Codex/Gemini CLI MCPs, skills, commands, subagents, and global rules into one reversible plugin | Day-one migration from Claude Code without modifying `~/.claude/` | All plans (App, CLI) |
| **`/plugin`** | Browse, install, enable, disable, or create plugins from the Marketplace | Adding OAuth/guided-credential integrations (Gmail, Linear, Figma) or packaging skills | All plans (App, CLI) |
| **`/antigravity-guide`** | Answers Antigravity usage and config questions directly from official docs | Looking up settings, flags, or customization syntax without leaving chat | All plans (App, CLI) |

Useful CLI utilities in `agy`: `/diff` (interactive diff + inline `C` comments), `/context` (token breakdown), `/resume` (reopen CLI threads or import App copies), `/usage` (quota check), `/voice` (live voice or dictation), `/effort` (thinking level), and `/permissions`.

---

## 8. Hotkeys, Worktrees & Mid-Run Steering

- **Native Git Worktrees from the composer:** Click **New Worktree** in the composer when starting a parallel branch task so Antigravity isolates changes in a fresh Git worktree without touching your main working directory.
- **Steer mid-run without waiting (`Alt + M`):** Keep typing feedback while an agent is still executing. Messages queue by default (`queuedMessages`); press **`Alt + M`** to flip a message to send-immediately mid-turn.
- **Iteration habit:** Never judge an agent on V1. Give concrete feedback, share a reference, and ask *"Give me your top 3 ideas to make this meaningfully better"* between V2 and V3.

Press **`Option + Cmd + /`** anytime to open the full macOS Shortcuts sheet:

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
| `Cmd + L` / `C` (with selection) | `Cmd + L` quotes selections (responses, files, diffs, web, PDFs); `C` comments in App web/PDFs and CLI `/diff` |
| `Cmd + E` (terminal selection) | Launch `/btw` side question from a terminal error |
| `Ctrl + M` / `Option + M` | Voice dictation (`F5` in CLI) / mute mic in live Voice mode (`F6` in CLI) |
| `Alt + M` | Toggle queue vs send-immediately on mid-run feedback |

CLI (`agy`) power keys: `Shift + Tab` (cycle modes), `Alt + J` (jump to subagent waiting for approval), `Ctrl + K` (approve in place), `Alt + S` (`/swarm board`).

---

# Step 3: Build & Verify

## 9. Orchestrator & `/btw` Side Questions

### Orchestrator (Planner + Executor in One Turn)
Configure under `Settings -> Models -> Orchestrator Settings` (paid Pro/Ultra local conversations; Enterprise is fixed to Carbon High + Hydrogen High). Planner can be `Gemini 4 Neon`, `Carbon`, or `Claude Opus 5.5`; Executor can be `Gemini 4 Hydrogen`, `Neon`, or `Claude Sonnet 5.5`, saving tokens by letting a frontier planner hand routine edits to a cheaper executor:

```mermaid
sequenceDiagram
    participant User
    participant Planner as Planner (Neon / Carbon / Opus 5.5)
    participant Executor as Executor (Hydrogen / Neon / Sonnet 5.5)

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
- **`/btw`:** Forks conversation history into a read-only-guided Side Question with workspace read access so quick lookups never pollute your main thread (unlike Claude Code's tool-less ephemeral `/btw`). Great for checking status while a `/swarm` runs. Read-only is prompt-guided rather than a hard sandbox; multi-turn tabs, **Insert into main conversation**, and **Promote to Conversation** are App features (CLI `/btw` is a single-turn card).
- **`/generative_ui`:** Generates a single-file sandboxed interactive HTML/SVG diagram inline or in the side panel (App only).

```text
/btw Which style-guide QC checks does render.sh enforce before taking the screenshot?
/generative_ui Build an interactive comparison diagram showing when to choose Orchestrator, /boost, /swarm, /teamwork, and /run-workflow
```

---

## 10. Browser Use: Built-In vs Live Chrome

**How Browser Use differs from APIs and Playwright scripts:**
- **Versus an official API:** Always use an API when one exists (for example, YouTube video descriptions have an API; **pinned comments do not**).
- **Versus Playwright scripts:** No brittle CSS selectors to maintain; a Gemini Flash browser agent adapts to minor UI changes live.
- **Multimodal video watching superpower:** Unlike screenshot-only browser tools, Gemini natively understands video. You can link a tweet, Loom, or product demo and tell `/browser` to open and **watch the actual video** to analyze motion, pacing, or UI behavior.
- **Built-in `/browser` vs Live Chrome MCP (App vs CLI):**
  - On **Antigravity App personal accounts (`v2.30.0+`)**, `/browser` (and plain-language browser prompts) drives Antigravity's built-in side-panel browser: zero setup, fastest, parallel tabs, persistent login profile, and inspects console errors and sanitized network logs. To use your existing Chrome tabs or Lighthouse/heap snapshots/throttling/`evaluate_script`, add `chrome-devtools-mcp --autoConnect` and ask a **Flash subagent without `/browser`**.
  - In **Antigravity CLI (`agy`)** (and App business/enterprise accounts), `/browser` **automatically** launches Chrome DevTools MCP against local Chrome (`v144+`) once remote debugging is enabled, with no manual `mcp_config.json` required.

**When not to use either:** Skip browser automation whenever a REST/GraphQL API or CLI exists, when you only need static docs (`search_web` or `curl` is faster and cheaper), or when you need OS-level desktop control outside the browser and workspace files (not supported).

| Mode | Speed & Setup | Best For | Catch |
|---|---|---|---|
| **Built-in `/browser`** (App personal accounts `v2.30+`) | **Fastest**, zero setup, dedicated **Gemini Flash** subagent in App side-panel browser, parallel tabs, zero focus theft | Localhost app testing, watching video references, console/network error checks, persistent logins | Isolated profile (no Chrome cookies), no Lighthouse, heap snapshots, or `evaluate_script` |
| **Live Chrome (`chrome-devtools-mcp --autoConnect`)** | Auto in CLI `/browser`; 30-second setup in App personal (`02-browser-use/mcp_config.chrome.json` + 1 checkbox) | Existing logged-in Chrome tabs, Lighthouse audits, heap snapshots, throttling, `evaluate_script` | In App personal accounts, skip `/browser` and ask a **Flash subagent** to use `chrome-devtools` MCP tools |

**Live Chrome setup for App personal accounts** (config in [`02-browser-use/mcp_config.chrome.json`](02-browser-use/mcp_config.chrome.json)):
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

### Copy-paste Browser Use prompts

```text
# 1. Local app QA stress test + intentional failure + self-recovery (localhost)
/browser Open http://localhost:8765 and run a full visual QA pass:
1. On the first card, clear the Text input, type "Mixed Case Test", and click Re-render to verify the style-guide QC gate rejects mixed case and displays a red QC FAIL error box.
2. Read the error message, fix the Text input to "WORTH IT?", click Re-render, and wait for the green QC PASS badge and updated preview image.
3. On the second card, change Text to "ZERO HYPE" and click Re-render. On the third card, change Text to "SWITCH?" and click Re-render.
4. Click "320px Feed Card" in the header so all 3 cards shrink to YouTube feed size, visually compare readability across all 3, and pick the clearest one.
5. Switch back to "16:9 Full", click Save on your winning card, click the "Saved" filter button to verify only the saved card appears, and take a final screenshot.

# 2. Multi-viewport responsive + interactive tab audit
/browser Open http://localhost:8766/course-guide.html at desktop width (1440x900). Click through the 5-Step Course Roadmap links and every interactive diagram tab to verify each SVG renders cleanly. Then resize to mobile width (390x844), check for horizontal overflow or clipped labels, and report a short pass/fail audit with screenshots.

# 3. No-API authenticated workflow (YouTube pinned comments)
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this comment, pin it, and verify the Pinned badge before moving to the next video: <your CTA link>

# 4. Multimodal native video watching (Gemini watches the video directly)
/browser Open https://www.youtube.com/watch?v=7I8B7CQky0Y, watch the first 2 minutes of the video, and break down its visual structure, pacing, on-screen graphics, and intro hook with timestamps.

# 5. Live Chrome DevTools MCP (App personal accounts: skip /browser and use a Flash subagent)
Spawn a Flash subagent using the chrome-devtools MCP tools to inspect my currently open localhost tab, check the console for errors, and summarize any failed network requests.
```

---

## 11. Review Pane, External Tools & MCP Apps

- **Review pane:** Switch between `Uncommitted`, `Branch`, `Agent Edits`, or single-turn diffs. Hover any diff line, click **`+`** to add inline PR comments (batched as a chip on your next message), and click **Commit** with an empty message box to auto-generate the commit message. (In CLI: `/diff` + `C`.)
- **Marketplace plugins:** One-click OAuth or guided credential setup for Gmail, Google Docs, Sheets, Slides, Drive, Calendar, Linear, Figma, Cloudflare, etc. Sync automatically between App and CLI. Gmail pauses for human confirmation before sending.
- **MCP Apps (`v2.34.0+`, App only):** MCP tools can render real interactive HTML UIs inline in chat (up to 800px), in the side panel (`aux_pane`), full-page (`global`), or as custom file viewers/editors for local files (`file`, up to 10 MiB). In the CLI, the same tools fall back to plain-text MCP output. Scaffold one with `/mcp-app-development`.

---

# Step 4: Scale with Multi-Agent

## 12. Multi-Agent Architecture

```mermaid
flowchart TD
    Start["What kind of job?"] --> Single{"One focused task?"}
    Single -- "Everyday feature/fix" --> Orch["Orchestrator (Pro+)"]
    Single -- "One hard bug / race condition" --> Boost["/boost (Paid)"]
    Single -- "Quick side lookup" --> Sub["Subagent or /btw (Free)"]
    Start --> Multi{"Multi-part task?"}
    Multi -- "Peers + @verifier on a board" --> Swarm["/swarm (Free)"]
    Multi -- "Repeatable loop / N files" --> WF["/run-workflow Python (Free)"]
    Multi -- "Multi-day migration" --> Team["/teamwork (Paid)"]
    Multi -- "Across separate repos" --> Conv["ConversationService API (Free)"]
```

### Quick guide: `/boost` vs `/swarm` vs `/teamwork` vs `/run-workflow`
- **`/boost` (Paid, App/CLI):** For when the problem is **hard** rather than broad (race conditions, subtle bugs, tricky algorithms, tightly coupled refactors). Starts immediately; an orchestrator runs iterative implement, challenge, fix, and test-verification rounds where improvement workers actively try to break prior attempts.
- **`/swarm` (Preview, Free on all plans, App/CLI):** For when work is **broad** and workers need to talk to each other on a live message board across files, packages, or investigation tracks, with an optional cross-model `@verifier`. (Enterprise orgs must enable Swarm in admin settings.)
- **`/run-workflow` (Free on all plans, App/CLI):** For when you already know the exact repeatable steps, loops, or N-item fan-out and want Python to enforce JSON gates at lower token cost.
- **`/teamwork` (Paid, App/CLI):** For **multi-hour or multi-day** campaigns (repo-scale migrations, simulations, deep research). Starts with a scoping interview, then runs specialized roles (`Sentinel`, `Project Orchestrator`, plus independent `Critic`, `Challenger`, and `Success Auditor` gates per milestone) in a dedicated `~/teamwork_projects/<project>` directory.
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
- **Available on all plans, including Free** (Preview in App and CLI; pinning `@verifier` to Claude Opus 5.5 requires paid non-trial Pro/Ultra).
- **Idle workers sleep at zero token cost:** Waiting workers or a waiting coordinator consume nothing until another member `@mentions` them on the board.
- **Check in without interrupting:** Use `/btw` while a swarm runs to ask for a progress estimate without breaking the coordinator's stride.
- **Isolated working copies:** When multiple workers edit or build at the same time, the coordinator can give each worker its own isolated working copy so edits do not collide.
- **Visual inspection:** Open the **Swarm** side panel for **Board** (live Slack-style feed), **Members** (click any worker to message it directly), and **Graph** (animated step-by-step replay of who messaged whom). In the CLI, run `/swarm board` (or press `Alt + S` when your macOS terminal sends Option as Alt/Meta).
- **Cross-model superpower:** Pin `@verifier` to a different model family so Claude Opus 5.5 audits Gemini 4 Neon's diffs before you ever look at them (requires paid Pro/Ultra).

**Three copy-paste Swarm demos (starting with the highest-ROI read-only use case):**

```text
# 1. Adversarial plan review before writing a single line of code (Free, read-only)
/swarm Review this plan and find anything that does not make sense. Spawn @architect (simplicity & UX), @runtime (edge cases & real code checks), and @security (trust boundaries & storage) to audit every claim against the live codebase, cross-check findings on the board, and return ranked blockers before we implement.

# 2. Cross-model implementation and verification
/swarm Add tests for module A and module B. Give each module its own worker, run @verifier on Claude Opus 5.5 to audit both diffs for edge cases, and run the full test suite.

# 3. Parallel read-only codebase investigation
/swarm Find why our app startup is slow. Spawn three read-only investigators for imports, config loading, and database init, cross-check findings on the board, and return a ranked fix list.
```

> **Real-world payoff of Swarm plan review:** Running `/swarm` over a design plan in a real Go repo caught 7 critical blockers before implementation even started, including a secret-exfiltration violation in webhook notifications, a trust-boundary bug on untrusted runners, and a false "no DB migration needed" assumption disproved against the actual SQLite/Postgres schema. Plan review is the ideal `/swarm` demo because it is 100% read-only, free, and benefits directly from specialists challenging each other on one shared board.

### Cross-Project Coordinator (Avoid the Mega-Project Trap)
Do **not** dump N unrelated repos into one Multi-Folder Project (it causes `AGENTS.md` rule bleed into the 20K budget, noisy worktrees across every repo, and wider permission blast radius). Reserve Multi-Folder Projects for 2 to 3 tightly coupled repos (e.g. frontend + backend).

```mermaid
flowchart LR
    Ops["operations (Chief of Staff Thread)"]
    Manifest["~/.gemini/config/skills.json (Shared Skills)"]
    P1["Project: repo-a (own worktree + AGENTS.md)"]
    P2["Project: repo-b (own worktree + AGENTS.md)"]

    Manifest -. "shares selected skills" .-> P1
    Manifest -. "shares selected skills" .-> P2
    Ops -- "CreateConversation(projectId)" --> P1
    Ops -- "CreateConversation(projectId)" --> P2
```

- Keep **one Antigravity Project per repo**.
- Share reusable skills via [`04-multi-project-config/skills.json`](04-multi-project-config/skills.json) in `~/.gemini/config/skills.json`.
- Talk to one master thread and dispatch sidebar worker threads into other projects using Antigravity's built-in `conversations` skill (`ConversationService` API; the agent resolves `projectId` via existing threads and may ask once to run `curl` outside the sandbox):
  ```text
  Open a new thread in the sidebar in my <other-project> to audit open TODOs and summarize them, using flash.
  ```

---

## 13. Dynamic Workflows (`/run-workflow`)

Available on **all plans including Free**. Dynamic Workflows let you run Antigravity agents from a plain Python script: Python handles deterministic work like running `git` or `gh`, looping, filtering, and sorting, while `agent()` calls full Antigravity agents that return structured JSON on your existing plan with no API key or SDK setup. Think of it as a **saved `Makefile` for coding agents**.

Never run these scripts directly with `python3`: `/run-workflow` executes them on Antigravity's bundled Python runtime and injects `args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`.

### Why use it instead of chat, skills, or subagents

- **Repeatable:** Save the Python script once and every run executes the exact same steps, models, and checks instead of relying on how an agent interprets a prompt that day.
- **More reliable:** Python controls the list, loop, and JSON checks, so the agent cannot skip item 14 out of 20, drift off your rules, or forget to stop after 2 retries.
- **Saves money and quota:** On a 20-file audit or 20-issue GitHub triage, normal chat burns 20+ expensive main-model turns on a snowballing context window, and chat subagents still wake your main model repeatedly to read 20 prose essays. A Dynamic Workflow spends **0 tokens** on Python discovery, filtering, and sorting, runs cheap `flash` workers on tiny 1-item contexts, and makes **0 or 1** synthesis call only if something is flagged.

### Best practical use cases

- **Issue triage:** `gh issue list` -> parallel `flash` codebase check per issue -> sorted into obsolete, quick wins, and large work.
- **Pre-PR diff audit:** `git diff` -> parallel `flash` review per file -> conditional synthesis verdict only when flagged.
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
- [`03-dynamic-workflows/pr_audit.py`](03-dynamic-workflows/pr_audit.py): Deterministic Python git discovery + inlined per-file diffs -> parallel Flash audit -> conditional synthesis verdict (`verdict_model` defaults to `"inherit"` so it runs on Free plans; pass `verdict_model="pro"` on paid plans)
- [`03-dynamic-workflows/build_loop.py`](03-dynamic-workflows/build_loop.py): Plan -> Implement -> 3 parallel fresh Flash reviewers (fed deterministic Python diffs) -> up to 2 fix rounds with final verification

```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with limit=10
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
```

---

# Step 5: Customize, Automate & Verdict

## 14. `AGENTS.md`, Rules, `/learn` & JSON Hooks

- **Rules vs Skills vs Workflows:** **Rule** (`AGENTS.md` always-on; `.agents/rules/*.md` activated via `always_on`, `model_decision`, `glob`, or `manual`) = persistent guardrail ("always use `zod`"). **Skill** (`SKILL.md`) = on-demand playbook loaded when relevant, automatically exposed as `/<skill-name>`. **Workflow** (`/run-workflow`) = deterministic Python code loop with JSON gates.
- **3 silent traps to avoid:**
  1. `.agents/rules/*.md` **must** start with YAML frontmatter (`trigger: always_on | model_decision | glob | manual`). Missing or camelCase triggers (`alwaysOn`) are silently dropped. (`AGENTS.md` uses no frontmatter; `manual` is App-only.)
  2. Directory scanning is **one level deep**. Nested folders (`.agents/rules/security/keys.md`) are skipped unless registered in `.agents/rules.json` / `.agents/skills.json`. Rules walk **up** from workspace folder (App) or CWD (CLI) to repo root, never down into subdirectories (unlike Claude Code's lazy nested `CLAUDE.md` loading).
  3. Any single rule file over **24 KB (24,000 bytes)** (after expanding `@[label](path)` includes) **truncates** on line boundaries; exceeding the **20,000-token total rules budget** auto-demotes the largest rules to path pointers.
- **`/learn`:** Reviews your corrections in the session and drafts `learning_proposal.md` before updating `AGENTS.md` or creating a skill.
- **JSON Lifecycle Hooks (`.agents/hooks.json` or `~/.gemini/config/hooks.json`):** Run shell scripts on `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, and `Stop` (e.g. auto-format after `edit_file`). **Three breaking differences from Claude Code hooks:** they live in `.agents/hooks.json` (not `settings.json`), match **snake_case** tool names (`run_command`, `edit_file`, not `Bash`/`Edit`), and `PreToolUse` controls allow/deny via **exit code `0` + JSON on stdout** (`{"decision":"allow"}` or `{"decision":"deny","reason":"..."}`); non-zero exit codes (like Claude Code's exit code 2) fail open in user/workspace hooks (`{}` is `PostToolUse`).
- **`/goal`:** Activates a goal stop hook that intercepts premature stops and prompts the agent to audit deliverables against real build/test output before completing.

```text
/learn Review the corrections I gave you in this session and draft a learning proposal for AGENTS.md
/goal Add a POST /api/thumbnails/{id}/duplicate endpoint with pytest coverage, verify it in /browser at http://localhost:8765, and do not stop until pytest passes with zero warnings.
/automation Every Monday at 9am, triage new open GitHub issues in my repo and summarize quick wins
```

---

## 15. Automations, Phone Access, Remote Agents & CLI (`agy`)

### Recurring Automations (`/automation`)
- Use `/automation` in the App to turn any repeatable job (weekly digest, daily PR triage, inbox summary) into a standing scheduled task outside a single chat thread.
- Pick a cost-effective model like **Hydrogen** or **Neon Medium** per automation, pin timezones with `CRON_TZ=<zone>`, and note that new automations start **Paused** in the Automations tab until you review and enable them.
- Backed locally by **Sidecars** (`~/.gemini/config/sidecars/<id>/sidecar.json`, App only, enabled in `~/.gemini/config/config.json`) that can trigger `agentapi new-conversation` with a `projectId` from cron, webhooks, or file watchers.

### Remote Agents vs Remote Control vs Connect over SSH
Official docs: [antigravity.google/docs/remote-agents](https://antigravity.google/docs/remote-agents/)

Antigravity gives you three ways to run agents away from your desk. Pick based on where your files and toolchains live:

| Dimension | Remote Agents (Cloud) | Remote Control (Your Mac) | Connect over SSH |
|---|---|---|---|
| **Where it runs** | Isolated, Google-managed cloud sandbox | Your own desktop workstation | Your own 64-bit Linux host over OpenSSH |
| **Laptop required?** | **No** (keeps running with Mac closed or offline) | Yes (host must stay powered on and online) | Linux host must stay online |
| **Workspace & files** | Attached GitHub repos (OAuth), Google Drive files, uploaded files (`<= 8 MiB/file`, `50 files / 100 MiB` per project, `2 GiB` account total at `/home/antigravity/upload`) | Local filesystem folders, local toolchains, Git worktrees | Remote Linux filesystem |
| **Eligibility** | Personal Google Account on **Google AI Pro** or **Ultra** (rolling out gradually; not Free, Plus, or Workspace/Cloud business accounts) | Local App or CLI (`agy remote-control start`) | Antigravity App (`v2.33.0+`) |
| **Best for** | Async repo tasks, mobile workflows, cloud `/swarm`, scheduled cloud Automations | Tasks needing local hardware, local dev servers, or uncommitted checkouts | Existing Linux dev boxes |

**Key Remote Agents capabilities worth knowing:**
- **Launch anywhere, continue anywhere:** Start from `antigravity.google.com` (Phone PWA via **Share -> Add to Home Screen**), the desktop App (switch composer runtime from **This Computer** to **Remote**, or **Clone from This Computer** for GitHub repos), or CLI (`agy --remote-agent`, CLI `1.4.12+`).
- **Environment setup (`.agents/environment.json` & `/env-setup`):** Each new remote conversation starts in a fresh sandbox. Run **`/env-setup`** in any remote chat to inspect attached repos, verify install commands, and either open a PR adding `<repo>/.agents/environment.json` (`{"install": "...", "terminals": [{"name": "...", "command": "..."}]}`) or save a per-project `/home/antigravity/env-setup.sh`.
- **Network secrets vs Environment variables (huge security win):**
  - **Network secrets (`+ Add secret`):** Never exposed inside the sandbox. Google's outbound proxy injects the secret only on HTTP requests to your allowlisted hosts (Bearer token, custom header, Basic auth, cookie, or query param). Use these for API keys and tokens so prompt injection cannot read or exfiltrate them.
  - **Environment variables (`+ Add variable`):** Standard shell `KEY=VALUE` variables (with `.env` paste support) readable by code inside the sandbox.
- **Full cloud dev workspace:** Includes built-in **cloud browser use** (watch live on desktop web at `antigravity.google.com`), **live localhost app previews** (desktop web), interactive cloud terminal, Git Review/commit/push, cloud **Automations** (runs even with your Mac closed), and cloud **`/swarm`**.
- **Rules, skills & plugins in the cloud:** Automatically loads repo `AGENTS.md`, `GEMINI.md`, `.agents/skills/`, and uploaded personal skills (up to `2 MiB` / `100 files` under `Customizations -> Skills -> + Add Skill`), plus Marketplace plugins (GitHub, Google Workspace, partner tools). Private GitHub repos in one project must belong to the same user or org owner.
- **Permissions & current limitations:** Default remote preset is **`Always proceed (Turbo)`** inside the isolated cloud sandbox; **`Auto`** is not available on Remote Agents yet. In CLI `--remote-agent` sessions, `--print`, `GEMINI_API_KEY`, `/diff`, `/fork`, `/rewind`, `/btw`, `/codesearch`, voice mode, local `!` commands, and local-only MCPs/skills are not supported yet.

```bash
# Start or continue a cloud Remote Agent from the CLI (v1.4.12+)
agy --remote-agent
agy --remote-agent --project="My project"
agy --remote-agent --new-project
agy --remote-agent -c

# Or drive your awake Mac from your phone PWA via Remote Control
agy remote-control start --name "my-mac"
```

### Antigravity CLI (`agy`)
Official repo: [github.com/google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli)

```bash
# Install on macOS / Linux
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Launch interactive TUI
agy

# Headless mode (works on all plans incl. Free with Hydrogen; Neon/Orchestrator on Pro/Ultra)
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```

- Runs the **exact same core agent engine** as the desktop App, sharing plugins, skills, rules, hooks, and MCP servers via `~/.gemini/config/` (CLI keeps its own permission rules in `~/.gemini/antigravity-cli/settings.json`).
- Supports **importing a copy** of desktop App conversations into the CLI (`/resume` -> **Other** tab -> `Y`), SSH browser-loop sign-in, `/diff` with inline `C` comments, `/context`, `/swarm board`, and multi-agent ergonomics (`Alt + J` teleport to waiting subagent, `Ctrl + K` approve in place).

---

## 16. Python SDK vs Google ADK & The Honest Verdict

> **Antigravity SDK is to Google ADK what the Claude Agent SDK is to LangGraph.**

| Dimension | `agy -p` (CLI) | Antigravity Python SDK | Google ADK |
|---|---|---|---|
| **Auth** | Existing Antigravity plan (Free Hydrogen; Pro/Ultra Neon & Claude) | `GEMINI_API_KEY`, Vertex AI, or **100% offline local models** (LiteRT Gemma 4 / Ollama) | `GEMINI_API_KEY` / Vertex AI (plus LiteLLM / Ollama adapters) |
| **Built-in coding harness** | Full | **Built-in coding tools** (files, shell, web, subagents) + `SKILL.md` + MCP | Build tools yourself |
| **Python integration** | Stdout text, `--output-format json\|stream-json`, `--json-schema` | Native Python tools, Pydantic `response_schema`, async `ask_user` approval callbacks | Full custom graph control |

**Billing catch & when to pick which:** The Python SDK does **not** use consumer Pro/Ultra subscriptions. Use **Python SDK** for headless CI/cron jobs, backend services, Pydantic outputs, or offline local models (`LiteRTAgentConfig` / `LocalOpenAIAgentConfig`). Use **`agy -p`** for quick local shell scripts or local web tools billed to your existing Antigravity plan (Free or Pro/Ultra). Use **`/run-workflow`** for interactive multi-agent loops inside Antigravity. See [`05-python-sdk/pr_auditor.py`](05-python-sdk/pr_auditor.py) for a minimal read-only Pydantic repo auditor.

### The Honest Verdict: Antigravity vs Claude Code

**Where Antigravity wins:**
- Voice Dictation + Gemini Live Voice mode (real two-way steering + voice approvals)
- Built-in parallel Flash `/browser` (with native video watching) + 30-second live Chrome `--autoConnect`
- Free `/run-workflow` Python orchestration and free `/swarm` board (especially adversarial plan review)
- Claude Sonnet 5.5 and Opus 5.5 included inside the same paid plan
- Cross-project sidebar worker threads via `ConversationService`, persistent Phone Remote Control, and cloud **Remote Agents** (with proxy-injected Network Secrets, cloud browser, and cloud `/swarm`)

**Where it still falls short:**
- Google Workspace billing wall (needs personal `@gmail.com` for Pro/Ultra)
- No OS-level computer use outside browser and workspace
- SSH host support is 64-bit Linux only (no macOS host)
- Local OS sandboxes (`sandbox-exec`) are local dev only, not multi-tenant production
- Python SDK is not covered by consumer Pro/Ultra plans

**Bottom line:** You do not have to pick one. Use Antigravity as your multi-agent workbench for Voice, browser verification, Swarm plan reviews, and Python review loops, or stay in Claude Code and call `agy -p` whenever you want Gemini 4 Neon.
