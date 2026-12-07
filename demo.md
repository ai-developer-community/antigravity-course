# Live Demo Runbook (Tight 5-Demo Filming Spine)

Copy-pasteable prompts and commands for **The Best Antigravity Course in the World** (Desktop App + CLI, target **35–42 min**).

One running project carries the entire course from **Skill -> App -> Browser QA -> Multi-Agent Scale -> Automation**: start from your real **`~/.gemini/config/skills/youtube-thumbnail/`** skill (with scripts, style guide, and assets), then turn it into **`~/Code/github/owainlewis/thumbnail-studio`** (`http://localhost:8765`). Secondary and bonus demos live at the bottom so you do not overstuff the recording.

## Pre-flight (before hitting record)

```bash
git status
agy --version
agy models
```

- Open `course-guide.html` in a browser tab for the **5-Step Course Roadmap** intro and SVG B-roll.
- Set global permission preset to **`Auto`** (`Settings -> General -> Global Permissions`, or `Permissions -> This Computer` when Remote Agents are enabled; personal accounts only).
- Enable **Keep computer awake** and **Run in background** under `Settings -> App`.
- Switch sidebar **View Options** to **Group by Status**.
- Add `localhost` under `Settings -> Browser -> Browser Actuation Rules`.
- Start Thumbnail Studio on a clean `demo-filming` branch (reset between takes with `git checkout -B demo-filming main`):

```bash
cd ~/Code/github/owainlewis/thumbnail-studio
git checkout -B demo-filming main
uv run uvicorn server:app --port 8765
```

---

## Intro (~31s / 125 words, show `course-guide.html` 5-Step Roadmap)

> This video is a full course on Google Antigravity. By the end, you'll know how to set it up, build and test real apps, and decide whether it belongs in your workflow.
>
> If you use Claude Code or Codex, Antigravity is Google's coding agent for desktop and CLI, with Gemini 4 Neon and Claude models in one plan.
>
> We'll cover everything you need to know in five steps on one real project: starting with a thumbnail skill, turning it into a local app, testing it in the browser, scaling with swarms and Python workflows, and automating with rules and the CLI.
>
> I'll finish with an honest comparison against Claude Code. All of the resources are free in the description below. So, let's get into it.

---

## Main Filming Spine (~38 min total)

### Demo 1: Step 1, Setup, Models, Plugins, Migration & Starting From a Real Skill (~7 min)

1. Walk through the **5-Step Course Roadmap** in `course-guide.html`.
2. Show the model picker (`Gemini 4 Neon` on Medium/High + `Claude Sonnet/Opus 5.5` in the same paid plan; mention Google AI Pro already includes Antigravity Pro, and lower thinking effort on routine edits).
3. Toggle sidebar **View Options -> Group by Status**, show **Auto** permission preset, and open **Customizations** to show connected Google Workspace, Linear, and Figma plugins.
4. Run Claude Code migration in Antigravity chat:

```text
/migrate-agent-settings
```

**Terminal (if migrating user-scope `~/.claude/plugins/`):**
```bash
agy plugin import claude
```

5. **Show the real `youtube-thumbnail` skill bundle** (`~/.gemini/config/skills/youtube-thumbnail/`) so viewers see what a real skill looks like (not just a prompt):
   - `SKILL.md` (playbook + automatic `/youtube-thumbnail` slash command)
   - `references/style-guide.md` + `inspiration-notes.md` (Helvetica Bold, 100% UPPERCASE or lowercase, anti-squish tracking, Thomas Frank card layouts)
   - `scripts/render.sh` + `scripts/qc_layout.py` (deterministic Chrome DOM + portrait silhouette clearance checks, 4K `<2MB` YouTube JPEG export, 320px feed proof)
   - `resources/` (4K portrait cutouts, `cutout-silhouettes.json`, studio plates, verified brand logos)
   - Briefly show 2–3 final 4K exports produced by iterating V1 -> V13 (`GOOGLE NEON`, `BUILD APPS`, `CLAUDE CODE vs ANTIGRAVITY`) so viewers see the payoff immediately, then explain the next step: chat is great for one-offs, so let's build a local studio app directly on top of this skill.

**Optional 1-line chat check on the skill:**
```text
Read ~/.gemini/config/skills/youtube-thumbnail/SKILL.md and summarize the skill's folder layout, QC scripts, and assets in 5 bullets.
```

---

### Demo 2: Step 2, Plan the App From the Skill (Voice, Worktree & `/plan /grill-me`, ~7 min)

*Workspace: start from an empty folder or `thumbnail-studio` (click **New Worktree** in the composer first). Film the real `/plan /grill-me` interview and kick off the build, then cut to the tested `thumbnail-studio` checkpoint on `demo-filming` for Steps 3–5.*

1. Show **Voice Dictation (`Ctrl + M`)** vs **Live Voice (`Start Voice mode`)** for 30 seconds:

```text
# Speak into Ctrl + M (Voice Dictation):
Look at my youtube-thumbnail skill at ~/.gemini/config/skills/youtube-thumbnail/ and tell me the simplest architecture for a local web app that lets me tweak thumbnail text at zero LLM tokens using render.sh.
```

2. Stack `/plan /grill-me` to design **Thumbnail Studio** directly on top of the skill:

```text
/plan /grill-me Build a lean local web app called Thumbnail Studio on top of ~/.gemini/config/skills/youtube-thumbnail/. Reuse scripts/render.sh so editing headline text re-renders with full QC at zero LLM tokens, include a 320px YouTube feed preview toggle and Save filter, and shell out to local `agy -p` on my subscription when generating brand-new concepts.
```

3. While the agent runs, show `@` mention (`@server.py`) and send a mid-run steer with **`Alt + M`** (send-immediately vs default queue):

```text
Keep the app dependency-light (FastAPI + one static HTML file) and make sure failed QC renders preserve the typed text and display the exact render.sh error box.
```

---

### Demo 3: Step 3, Build, `/btw`, Browser Showstopper & Video Watching (~9 min)

*Workspace: `thumbnail-studio` (`http://localhost:8765` running).*

1. While an edit or check runs, show **`/btw`** (read-capable side question that does not pollute main context):

```text
/btw Which style-guide QC checks does render.sh enforce before taking the Chrome screenshot?
```

2. **Browser Showstopper 1 (Primary `/browser` demo: 15+ visible actions, zero login, live failure + self-recovery):**

```text
/browser Open http://localhost:8765 and run a full visual QA pass:
1. On the first card, clear the Text input, type "Mixed Case Test", and click Re-render to verify the style-guide QC gate rejects mixed case and displays a red QC FAIL error box.
2. Read the error message, fix the Text input to "WORTH IT?", click Re-render, and wait for the green QC PASS badge and updated preview image.
3. On the second card, change Text to "ZERO HYPE" and click Re-render. On the third card, change Text to "SWITCH?" and click Re-render.
4. Click "320px Feed Card" in the header so all 3 cards shrink to YouTube feed size, visually compare readability across all 3, and pick the clearest one.
5. Switch back to "16:9 Full", click Save on your winning card, click the "Saved" filter button in the header to verify only the saved card appears, and take a final screenshot.
```

3. **15-second Multimodal Video Watching clip (unique to Gemini):**

```text
/browser Open https://www.youtube.com/watch?v=7I8B7CQky0Y, watch the first 2 minutes of the video, and break down its visual structure, pacing, on-screen graphics, and intro hook with timestamps.
```

4. Open the **Review Pane** briefly to show inline `+` diff comments and one-click auto-commit message generation, then run `/compact` before scaling up.

---

### Demo 4: Step 4, Adversarial `/swarm` Plan Review & `/run-workflow` (~10 min)

1. **`/swarm` Adversarial Plan Review (Free, 100% read-only; show live Board + Graph side panel):**

```text
/swarm Review this plan and find anything that does not make sense. Spawn @architect (simplicity & UX), @runtime (edge cases & real code checks), and @security (trust boundaries & storage) to audit every claim against the live codebase, cross-check findings on the board, and return ranked blockers before we implement.
```

2. Mid-swarm status check without interrupting the coordinator:

```text
/btw How far along is the swarm and what blockers have they found so far?
```

3. **`/run-workflow` (Pick ONE live run, both verified end-to-end):**

*Option A (stays inside `thumbnail-studio`: zero-token Python A/B copy sweep + parallel Flash visual critics):*
```text
/run-workflow Run workflows/ab_copy_sweep.py with concept_id="ag-split-screen"
```

*Option B (real backend proof: triage 10 open GitHub issues in `owainlewis/machinist` in parallel on Flash):*
```text
/run-workflow Run 03-dynamic-workflows/issue_triage.py with repo="owainlewis/machinist" repo_dir="$HOME/Code/github/owainlewis/machinist" limit=10
```

---

### Demo 5: Step 5, `/learn`, `/automation`, `agy -p` & Honest Verdict (~6 min)

1. Turn session feedback into permanent repo rules:

```text
/learn Review the corrections I gave you in this session and draft a learning proposal for AGENTS.md
```

2. Show **Automations** tab with `/automation` (mention Hydrogen / Neon Medium + starts Paused):

```text
/automation Every Monday at 9am, triage new open GitHub issues in my repo and summarize quick wins
```

3. Run one headless CLI command in the terminal (`agy -p`, works on your existing plan):

```bash
agy -p "Summarize uncommitted git changes and flag any risks" --model "Orchestrator (Neon)"
```

4. Walk through **Remote Agents vs Remote Control** in 60 seconds using `course-guide.html` (and optionally show the **This Computer -> Remote** runtime toggle or `agy --remote-agent` + proxy-injected **Network Secrets** + `/env-setup`), mention Python SDK vs ADK briefly, and deliver the **Honest Verdict: Antigravity vs Claude Code**.

---

## Bonus / Repo-Only Demos (Do not film unless cutting extra B-roll)

Keep these in the repo for viewers who clone `antigravity-course`, or pull one in if you need backup B-roll.

**Live Voice two-way planning prompt:**
```text
I want to add a Duplicate Concept button and a Light versus Dark YouTube preview toggle to Thumbnail Studio. Ask me two quick questions about the edge cases before we write a plan.
```

**Interactive visual explainer (`/generative_ui`):**
```text
/generative_ui Build an interactive comparison diagram showing when to choose Orchestrator, /boost, /swarm, /teamwork, and /run-workflow in Google Antigravity
```

**Responsive + interactive tab audit on `course-guide.html` (`http://localhost:8766/course-guide.html`):**
```text
/browser Open http://localhost:8766/course-guide.html at desktop width (1440x900). Click through the 5-Step Course Roadmap links and every interactive diagram tab (Dynamic Workflows, Model Routing, Swarms, Browser Use, Customizations, Python SDK) to verify each SVG renders cleanly. Then resize to mobile width (390x844), check for horizontal overflow, clipped text, or overlapping labels, and report a short pass/fail audit with screenshots.
```

**Authenticated no-API YouTube pinned-comment batch (sign into YouTube once inside side panel first):**
```text
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this exact comment, pin it, and verify the Pinned badge before moving to the next video:

Build real AI software and systems with coding agents: https://aiengineer.co
```

**Live Chrome DevTools MCP (App personal accounts: skip `/browser` and delegate to Flash subagent):**
```text
Spawn a Flash subagent using the chrome-devtools MCP tools to inspect my currently open localhost tab, check the console for errors, and summarize any failed network requests.
```

**Cross-model `/swarm` build + `@verifier` on Claude Opus 5.5:**
```text
/swarm Add two features to Thumbnail Studio on this branch: @backend-worker adds POST /api/thumbnails/{id}/duplicate with pytest tests, and @ui-worker adds a Light/Dark YouTube feed background toggle in static/index.html. Give each worker an isolated working copy, then run @verifier on Claude Opus 5.5 to audit both diffs and run pytest.
```

**Cross-project sidebar worker (`ConversationService`):**
```text
Open a new thread in the sidebar in my machinist project to audit open TODOs and summarize them, using flash.
```

**Additional `/run-workflow` scripts (in repo):**
```text
# Pre-PR diff audit (verified)
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="HEAD~1"

# Generate 3 divergent thumbnail concepts (in thumbnail-studio)
/run-workflow Run workflows/generate_concepts.py with topic="Google Antigravity Full Course"

# Build-review-fix loop (in thumbnail-studio on demo-filming branch)
/run-workflow Run $HOME/Code/github/ai-developer-community/antigravity-course/03-dynamic-workflows/build_loop.py with task="Add a DELETE /api/thumbnails/{id} endpoint that removes non-saved concepts with pytest coverage"
```

**`/boost`, `/goal`, Phone Remote & Python SDK:**
```text
/boost Audit server.py in Thumbnail Studio for security issues, path traversal edge cases, and concurrency bugs when two browser tabs re-render the same concept at once.

/goal Add a POST /api/thumbnails/{id}/duplicate endpoint in server.py with a Duplicate button in static/index.html, add pytest coverage in tests/test_server.py, verify it in /browser at http://localhost:8765, and do not stop until uv run pytest -v passes with zero warnings.
```

**Remote Agents (cloud sandbox, laptop closed), Phone Remote & Python SDK:**
```bash
# Cloud Remote Agent (CLI 1.4.12+, personal Pro/Ultra; inside chat run /env-setup to create .agents/environment.json)
agy --remote-agent --new-project

# Drive your awake Mac from your phone PWA
agy remote-control start --name "my-mac"

# Python SDK (requires GEMINI_API_KEY)
export GEMINI_API_KEY="your_api_key_here"
uv run --with google-antigravity --with pydantic python 05-python-sdk/pr_auditor.py
```
