# 04: Multi-Project Setup & Rules

Do **not** dump N unrelated repos into one mega Multi-Folder Project (it causes `AGENTS.md` rule bleed into the 20K-token budget, worktrees across every repo at once, and wider permission blast radius). Reserve Multi-Folder Projects for 2 to 3 tightly coupled repos (e.g. frontend + backend).

## Clean cross-repo pattern

1. Keep **one Antigravity Project per repo**.
2. Share reusable skills from one central repo by copying [`skills.json`](skills.json) to `~/.gemini/config/skills.json` and updating the path.
3. Dispatch sidebar worker threads across other projects from one master thread using the built-in `conversations` skill (`ConversationService` API):

```text
Open a new thread in the sidebar in my <other-project> to audit open TODOs and summarize them, using flash.
```

## Cross-model `/swarm` verification (`/swarm` is Free; Claude Opus 5.5 requires paid Pro/Ultra)

```text
/swarm Add tests for module A and module B. Run @verifier on Claude Opus 5.5 to audit both diffs and run the test suite.
```

## 3 silent `AGENTS.md` and rules traps

1. `.agents/rules/*.md` must start with YAML frontmatter (`trigger: always_on | model_decision | glob | manual`). Missing or camelCase triggers (`alwaysOn`) are silently dropped (`AGENTS.md` uses no frontmatter).
2. Scanning is one level deep: nested folders under `.agents/rules/` are skipped unless listed in `.agents/rules.json`, and subfolders below workspace root are not auto-loaded (unlike Claude Code's nested `CLAUDE.md`).
3. Rules cap at 24 KB per file and 20,000 tokens total, auto-demoting oversized files to pointers.
