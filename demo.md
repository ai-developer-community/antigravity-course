# Live Demo Runbook (5-Step Filming Order)

Copy-pasteable prompts and terminal commands in logical beginner-to-pro filming order for **The best Google Antigravity course in the world (100% FREE)** (Desktop App + CLI, 35-50 min).

## Pre-flight (before hitting record)

```bash
git status
agy --version
agy models
export GEMINI_API_KEY="your_api_key_here"   # Only needed for Step 5 Python SDK demo
```

- Open `course-guide.html` in a browser tab so you can show the **5-Step Course Roadmap** on camera during the intro and pull SVG diagrams as B-roll.
- Set global permission preset to **`Auto`** (`Settings -> General -> Global Permissions`, or `Permissions -> This Computer` when Remote Agents are enabled; personal accounts only).
- Enable **Keep computer awake** and **Run in background** under `Settings -> App`.
- Switch sidebar **View Options** to **Group by Status**.
- Add `localhost` under `Settings -> Browser -> Browser Actuation Rules`.
- Sign into YouTube once inside Antigravity's built-in browser side panel if filming the YouTube `/browser` demo.
- Start Thumbnail Studio locally in a separate terminal (on a clean `demo-filming` branch so you can reset between takes):

```bash
cd ~/Code/github/owainlewis/thumbnail-studio
git checkout -B demo-filming main
uv run uvicorn server:app --port 8765
```

---

## Intro (Read-Aloud, ~30s / 121 words, show `course-guide.html` 5-Step Roadmap)

> This video is a full course on Google Antigravity. By the end, you'll be able to set it up properly, build and test real features with it, and decide whether it belongs in your workflow.
>
> If you use Claude Code or Codex, Antigravity is Google's coding agent for desktop and CLI, with Gemini 4 Neon and Claude models in one plan.
>
> We'll cover everything you need to know in five steps: from installation and voice planning, to building and browser testing, to scaling up with swarms, Python workflows, and background automations.
>
> I'll demo everything on my own repos and finish with an honest comparison against Claude Code.
>
> All of the resources are free in the description below. So, let's get into it.

---

## Step 1: Setup (Install, Model Picker, Group by Status, Plugins, Migrate & Permissions)

1. Show `course-guide.html` 5-Step Course Roadmap on screen (30s intro hook).
2. Show the model picker (`Gemini 4 Neon` on Medium/High + Claude Sonnet/Opus 5.5 included in same plan).
3. Toggle sidebar **View Options -> Group by Status** and open **Customizations** to show connected Google Workspace, Linear, and Figma plugins.
4. Run Claude Code migration in Antigravity chat:

```text
/migrate-agent-settings
```

**Terminal (for enabled user-scope `~/.claude/plugins/`):**
```bash
agy plugin import claude
```

---

## Step 2: Plan & Control (Voice Dictation vs Live Voice, `/plan /grill-me`, `@` Mentions, Worktrees & Mid-Run Queue)

**Voice demo:** Contrast clicking the mic (`Ctrl + M` Voice Dictation into prompt box) vs clicking **Start Voice mode** (Gemini Live two-way call).

**Stack `/plan /grill-me` on Thumbnail Studio (Antigravity chat in `thumbnail-studio`, click `New Worktree` first):**
```text
/plan /grill-me Add a Light vs Dark YouTube feed preview toggle and a Duplicate Concept button to Thumbnail Studio
```

**Show `@` mention + mid-run queue (`Alt + M`):** Type `@server.py` to attach context cleanly, and send a follow-up note mid-turn to demonstrate queueing vs send-immediately (`Alt + M`).

---

## Step 3: Build & Verify (Orchestrator, `/btw`, `/browser` + Video Watching, Review Pane)

**Read-capable side question mid-task (Antigravity chat):**
```text
/btw Which style-guide QC checks does render.sh enforce before taking the Chrome screenshot?
```

**Interactive visual explainer (Antigravity chat):**
```text
/generative_ui Build an interactive comparison diagram showing when to choose Orchestrator, /boost, /swarm, /teamwork, and /run-workflow in Google Antigravity
```

**Built-in `/browser` on local Thumbnail Studio (`http://localhost:8765`, fastest, zero setup):**
```text
/browser Open http://localhost:8765. On the first thumbnail card, change the Text input to "FULL COURSE", click Re-render, wait for QC PASS and the updated preview, switch to the 320px Feed Card view to confirm 1-second readability, then click Save and verify the Saved filter shows the card.
```

**Built-in `/browser` no-API YouTube demo (sign into YouTube once inside Antigravity's side panel first):**
```text
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this exact comment, pin it, and verify the Pinned badge before moving to the next video:

Build real AI software and systems with coding agents: https://aiengineer.co
```

**Built-in `/browser` multimodal video watching (Gemini native video understanding):**
```text
/browser Open <URL-to-demo-video-or-tweet>, watch the video, and break down its visual pacing, transitions, and typography style so we can apply those lessons here.
```

**Live Chrome via `chrome-devtools` MCP (in App personal accounts skip `/browser` and delegate to a Flash subagent; in CLI `/browser` attaches automatically):**
```text
Spawn a Flash subagent using the chrome-devtools MCP tools to inspect my currently open localhost tab, check the console for errors, and summarize any failed network requests.
```

**Context checkpoint before scaling up:**
```text
/compact Keep our architecture decisions and list the remaining implementation steps
```

---

## Step 4: Scale with Multi-Agent (`/swarm`, `/boost`, `/teamwork`, Cross-Project & `/run-workflow`)

**`/swarm` 1: Adversarial plan review before coding (Free, 100% read-only — highest-ROI Swarm demo):**
```text
/swarm Review this plan and find anything that does not make sense. Spawn @architect (simplicity & UX), @runtime (edge cases & real code checks), and @security (trust boundaries & storage) to audit every claim against the live codebase, cross-check findings on the board, and return ranked blockers before we implement.
```

**Mid-swarm check-in without interrupting:**
```text
/btw How far along is the swarm and what blockers have they found so far?
```

**`/swarm` 2: Cross-model build + verification on `thumbnail-studio` (`@verifier` pinned to Claude Opus 5.5):**
```text
/swarm Add two features to Thumbnail Studio on this branch: @backend-worker adds POST /api/thumbnails/{id}/duplicate with pytest tests, and @ui-worker adds a Light/Dark YouTube feed background toggle in static/index.html. Give each worker an isolated working copy, then run @verifier on Claude Opus 5.5 to audit both diffs and run pytest.
```

**Cross-project sidebar worker (`ConversationService`):**
```text
Open a new thread in the sidebar in my machinist project to audit open TODOs and summarize them, using flash.
```

**`/run-workflow` 1 (in `thumbnail-studio`): Zero-token A/B copy sweep + parallel Flash visual critics:**
```text
/run-workflow Run workflows/ab_copy_sweep.py with concept_id="ag-split-screen"
```

**`/run-workflow` 2 (in `thumbnail-studio`): Generate 3 divergent thumbnail concepts in parallel + automated QC + visual critic loop:**
```text
/run-workflow Run workflows/generate_concepts.py with topic="Google Antigravity Full Course"
```

**`/run-workflow` 3 (real backend proof): Triage 10 open GitHub issues in `owainlewis/machinist` in parallel on Flash:**
```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with repo="owainlewis/machinist" repo_dir="$HOME/Code/github/owainlewis/machinist" limit=10
```

**`/run-workflow` 4: Repeatable pre-PR diff audit (Python diffs -> Flash per file -> conditional synthesis verdict):**
```text
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="HEAD~1"
```

**`/run-workflow` 5 (in `thumbnail-studio` on `demo-filming` branch): Build-Review-Fix loop:**
```text
/run-workflow Run $HOME/Code/github/ai-developer-community/antigravity-course/03-dynamic-workflows/build_loop.py with task="Add a DELETE /api/thumbnails/{id} endpoint that removes non-saved concepts with pytest coverage"
```

---

## Step 5: Customize, Automate & Ship (Rules, `/learn`, `/goal`, `/automation`, Phone Remote, `agy` & Python SDK)

**Turn session corrections into permanent rules or skills:**
```text
/learn Review the corrections I gave you in this session and draft a learning proposal for AGENTS.md
```

**Enforce verified completion before stopping:**
```text
/goal Refactor the config parser, update all unit tests, and do not stop until the full test suite and linter pass with zero warnings
```

**Schedule a standing weekly automation (pick Hydrogen or Neon Medium; starts Paused in Automations tab):**
```text
/automation Every Monday at 9am, triage new open GitHub issues in my repo and summarize quick wins
```

**Headless one-shot CLI on your existing Antigravity plan (Free with Hydrogen; Neon/Orchestrator on Pro/Ultra):**
```bash
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```

**Start Remote Control for your phone PWA (`antigravity.google.com`):**
```bash
agy remote-control start --name "my-mac"
```

**Antigravity Python SDK (one-line run with `uv`, requires `GEMINI_API_KEY`):**
```bash
uv run --with google-antigravity --with pydantic python 05-python-sdk/pr_auditor.py
```
