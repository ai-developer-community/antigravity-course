# 03: Dynamic Workflows (`/run-workflow`)

Dynamic Workflows run Python scripts (`phase`, `parallel`, `pipeline`, persistent multi-turn agents, and JSON Schema outputs) on Antigravity's bundled Python runtime. Works on **all plans, including Free**.

> Do not run these scripts directly with `python3`. Invoke them via `/run-workflow`, which executes the script on Antigravity's bundled Python runtime and injects `args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`.

## Included scripts

- [`build_loop.py`](build_loop.py) : Plan (read-only, inherits active model) -> Implement (persistent Builder) -> 3 parallel fresh `flash` reviewers (Correctness, Security, Simplicity) -> up to 2 fix rounds with final verification.
- [`pr_audit.py`](pr_audit.py) : Uses Python to discover and diff changed files against `base` (`main` for working-tree edits, `main...HEAD` for committed PR branches), fans out one `flash` reviewer per file, and synthesizes a PR verdict when issues are flagged.

## Run from Antigravity App or CLI

```text
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
/run-workflow Run 03-dynamic-workflows/pr_audit.py
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
```
