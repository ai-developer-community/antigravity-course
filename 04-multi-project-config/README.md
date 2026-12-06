# 04: Multi-Project Setup, Rules & Multi-Agent Modes

## What it is

How to structure Antigravity across multiple repositories without bloating your context budget, how rules differ from skills and workflows, and how to pick between `/swarm`, `/boost`, and `/teamwork`.

## Obvious comparisons where it is not obvious

- **Rules vs Skills vs Workflows:**
  - **Rules (`AGENTS.md`, `.agents/rules/*.md`):** Persistent guardrails (`AGENTS.md` is always-on; `.agents/rules/*.md` activates via `always_on`, `model_decision`, `glob`, or `manual`).
  - **Skills (`SKILL.md`):** On-demand playbooks loaded only when a task matches them.
  - **Workflows (`/run-workflow`):** Repeatable Python scripts that run loops, parallel `flash` workers, and JSON checks deterministically.
- **Multi-Folder Project vs One Project Per Repo:**
  - Putting N unrelated repos into one mega Multi-Folder Project bleeds every repo's `AGENTS.md` into one 20K-token budget, creates worktrees across every repo at once, and widens blast radius.
  - Keep **one Antigravity Project per repo**, share skills via [`skills.json`](skills.json), and dispatch sidebar threads across other repos using the `conversations` skill.
- **`/swarm` vs `/boost` vs `/teamwork` vs Subagents:**
  - **Subagent:** One quick delegated task.
  - **`/swarm` (Free):** Broad work split across named parallel peers plus a `@verifier` talking on a shared board.
  - **`/boost` (Paid):** One genuinely hard problem (race condition, tricky algorithm) attacked by iterative adversarial rounds.
  - **`/teamwork` (Paid):** Multi-hour or multi-day campaigns with milestone specs and independent `Critic` / `Auditor` gates.

## Clear use cases and examples

- **Adversarial plan review before coding (Free, read-only — highest ROI `/swarm` use case):** Spawn `@architect`, `@runtime`, and `@security` to audit a design plan against the real codebase and challenge each other on the board before writing any code:

```text
/swarm Review this plan and find anything that does not make sense. Spawn @architect, @runtime, and @security to verify every claim against the live codebase, cross-check findings on the board, and return ranked blockers before we implement.
```

- **Cross-repo audit without a mega-workspace:** Keep one project per repo and dispatch a sidebar worker thread into another repo:

```text
Open a new thread in the sidebar in my <other-project> to audit open TODOs and summarize them, using flash.
```

- **Cross-model verification (`/swarm` is Free; Claude Opus 5.5 requires paid Pro/Ultra):**

```text
/swarm Add tests for module A and module B. Run @verifier on Claude Opus 5.5 to audit both diffs and run the test suite.
```

- **Shared company skills across all repos:** Copy [`skills.json`](skills.json) to `~/.gemini/config/skills.json` and point it at one central skills repo.

## When to use vs when not to

- **Use a Multi-Folder Project when:** 2 to 3 tightly coupled repos must be edited together (for example, a frontend and backend API).
- **Do not use a Multi-Folder Project when:** Repos are unrelated; use one project per repo plus sidebar threads.
- **Use `/swarm` when:** Parallel workers need to coordinate on a live board. Use `/run-workflow` instead when you want a saved, deterministic Python pipeline.

## 3 silent `AGENTS.md` and rules traps

1. `.agents/rules/*.md` must start with YAML frontmatter (`trigger: always_on | model_decision | glob | manual`). Missing or camelCase triggers (`alwaysOn`) are silently dropped (`AGENTS.md` uses no frontmatter; `manual` is App-only).
2. Scanning is one level deep: nested folders under `.agents/rules/` are skipped unless listed in `.agents/rules.json`, and rules walk up from workspace folder (App) or CWD (CLI) to repo root, never down into subdirectories.
3. Single rule files over 24 KB (24,000 bytes, after `@[label](path)` includes) **truncate** on line boundaries; exceeding the 20,000-token total rules budget auto-demotes the largest rules to path pointers.
