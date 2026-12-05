"""Dynamic Workflow: Codebase-Aware GitHub Issue Triage on Flash.

Do not run directly with `python3`. Invoke via `/run-workflow` in Antigravity App
or CLI, which runs this on Antigravity's bundled Python runtime and injects
`args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`:

    /run-workflow Run 03-dynamic-workflows/issue_triage.py
    /run-workflow Run 03-dynamic-workflows/issue_triage.py with limit=10
    /run-workflow Run 03-dynamic-workflows/issue_triage.py with repo="owner/repo" repo_dir="/abs/path/to/repo" limit=10
"""

import json
import subprocess
from pathlib import Path

limit = args.get("limit", 10)
if not isinstance(limit, int) or limit < 1 or limit > 100:
    raise ValueError(f"limit must be an integer between 1 and 100, got: {limit!r}")

repo = args.get("repo")
if repo is not None and (not isinstance(repo, str) or not repo.strip() or repo.startswith("-")):
    raise ValueError(f"Invalid repo argument: {repo!r}")

repo_dir_arg = args.get("repo_dir")
if repo_dir_arg:
    repo_dir = Path(repo_dir_arg).expanduser().resolve()
    if not repo_dir.is_dir():
        raise ValueError(f"repo_dir does not exist: {repo_dir}")
else:
    root_proc = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if root_proc.returncode != 0:
        raise RuntimeError(f"Not inside a git repository: {root_proc.stderr.strip()}")
    repo_dir = Path(root_proc.stdout.strip())

phase("1. Fetch open GitHub issues (Python, 0 tokens)")
cmd = [
    "gh",
    "issue",
    "list",
    "--state",
    "open",
    "--limit",
    str(limit),
    "--json",
    "number,title,body,labels",
]
if repo:
    cmd.extend(["--repo", repo.strip()])

proc = subprocess.run(
    cmd,
    cwd=repo_dir,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace",
)
if proc.returncode != 0:
    raise RuntimeError(f"gh issue list failed: {proc.stderr.strip()}")

issues = json.loads(proc.stdout)
target_label = repo.strip() if repo else repo_dir.name
log(
    f"Fetched {len(issues)} open issue(s) for {target_label}: "
    + (", ".join(f"#{i['number']}" for i in issues) if issues else "none")
)

if not issues:
    log("No open issues to triage.")
else:
    phase(f"2. Investigate {len(issues)} issue(s) in parallel (Flash read-only)")

    def build_prompt(issue: dict) -> str:
        labels = ", ".join(lb["name"] for lb in issue.get("labels", [])) or "none"
        body = (issue.get("body") or "").strip()[:2500]
        return (
            f"Investigate GitHub issue #{issue['number']} against the local codebase at {repo_dir}.\n"
            f"Title: {issue['title']}\n"
            f"Labels: {labels}\n"
            f"Body:\n{body}\n\n"
            f"Read actual source files under {repo_dir} to verify whether this issue is still open/valid "
            "or already fixed/superseded, list up to 3 exact file paths involved (relative to repo root), "
            "estimate effort (small = <1h, medium = half-day, large = multi-day), and give a concrete 1-sentence assessment."
        )

    results = await parallel(
        issues,
        lambda issue: agent(
            build_prompt(issue),
            type_name="research",
            model="flash",
            role=f"Triage #{issue['number']}",
            schema={
                "type": "object",
                "properties": {
                    "kind": {"type": "string", "enum": ["bug", "feature", "chore"]},
                    "status": {
                        "type": "string",
                        "enum": ["valid_open", "already_fixed", "needs_clarification"],
                    },
                    "likely_files": {"type": "array", "items": {"type": "string"}},
                    "effort": {"type": "string", "enum": ["small", "medium", "large"]},
                    "assessment": {"type": "string"},
                },
                "required": ["kind", "status", "likely_files", "effort", "assessment"],
            },
        ),
    )

    phase("3. Rank and group triage results (Python, 0 tokens)")
    effort_rank = {"small": 0, "medium": 1, "large": 2}
    combined = sorted(
        zip(issues, results),
        key=lambda pair: (
            pair[1]["status"] != "already_fixed",
            effort_rank[pair[1]["effort"]],
            pair[0]["number"],
        ),
    )

    already_fixed = [(i, r) for i, r in combined if r["status"] == "already_fixed"]
    if already_fixed:
        log(f"Ready to close / already fixed ({len(already_fixed)}):")
        for issue, r in already_fixed:
            files = ", ".join(r["likely_files"][:3]) or "unknown"
            log(f"  - #{issue['number']} ({issue['title']}) [{files}]: {r['assessment']}")

    for effort in ("small", "medium", "large"):
        bucket = [
            (i, r)
            for i, r in combined
            if r["status"] != "already_fixed" and r["effort"] == effort
        ]
        if not bucket:
            continue
        log(f"\nEffort: {effort.upper()} ({len(bucket)}):")
        for issue, r in bucket:
            files = ", ".join(r["likely_files"][:3]) or "unknown"
            log(
                f"  - #{issue['number']} [{r['kind']}/{r['status']}] "
                f"{issue['title']} -> {files}: {r['assessment']}"
            )
