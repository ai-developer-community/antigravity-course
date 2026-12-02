# 03: Dynamic Workflows (`/run-workflow`)

Dynamic Workflows run agent-written Python (`phase`, `parallel`, `pipeline`, persistent multi-turn agents, and JSON Schema outputs) on Antigravity's bundled Python runtime. Works on **all plans, including Free**.

## Included scripts

- [`build_loop.py`](build_loop.py) : Plan (`pro` read-only) -> Implement (persistent Builder) -> 3 parallel fresh `flash` reviewers (Correctness, Security, Simplicity) -> Fix loop until approved.
- [`pr_audit.py`](pr_audit.py) : Fans out one `flash` reviewer per changed file against `main` and reports only flagged files.

## Run from Antigravity App or CLI

```text
/run-workflow Run 03-dynamic-workflows/build_loop.py with task="Add input validation to the signup route"
/run-workflow Run 03-dynamic-workflows/pr_audit.py
/run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main"
```
