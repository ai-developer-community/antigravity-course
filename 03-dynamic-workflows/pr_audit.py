"""Dynamic Workflow: Deterministic Git Discovery -> Parallel Flash Audit -> Verdict.

Do not run directly with `python3`. Invoke via `/run-workflow` in Antigravity App
or CLI, which runs this on Antigravity's bundled Python runtime and injects
`args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`:

    /run-workflow Run 03-dynamic-workflows/pr_audit.py
    /run-workflow Run 03-dynamic-workflows/pr_audit.py with base="HEAD~1"
    /run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main...HEAD"
"""

import json
import subprocess
from pathlib import Path

SKIP_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".lock"}
SKIP_NAMES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "Cargo.lock"}
MAX_BYTES = 150_000
MAX_DIFF_CHARS = 25_000

# Use base="main" for working-tree edits, "HEAD~1" for last commit, or "main...HEAD" for PR branches.
base = args.get("base", "main")
if not isinstance(base, str) or not base.strip() or base.startswith("-"):
    raise ValueError(f"Invalid base ref: {base!r}")

verdict_model = args.get("verdict_model", "inherit")

phase("1. Discover changed files (Python)")
root_proc = subprocess.run(
    ["git", "rev-parse", "--show-toplevel"],
    capture_output=True,
    text=True,
)
if root_proc.returncode != 0:
    raise RuntimeError(f"Not inside a git repository: {root_proc.stderr.strip()}")
repo_root = Path(root_proc.stdout.strip())

proc = subprocess.run(
    ["git", "diff", "-z", "--name-only", "--diff-filter=ACMR", base, "--"],
    cwd=repo_root,
    capture_output=True,
    text=True,
)
if proc.returncode != 0:
    raise RuntimeError(f"git diff failed for base={base!r}: {proc.stderr.strip()}")

raw_files = [p for p in proc.stdout.split("\0") if p]
files = [
    p
    for p in raw_files
    if Path(p).name not in SKIP_NAMES
    and Path(p).suffix.lower() not in SKIP_EXTS
    and (repo_root / p).is_file()
    and (repo_root / p).stat().st_size <= MAX_BYTES
]
skipped = len(raw_files) - len(files)
suffix = f" (skipped {skipped})" if skipped else ""
log(f"Found {len(files)} file(s) to audit against {base}{suffix}.")

if not files:
    log("Verdict: SHIP (no auditable files changed).")
else:
    diffs = {
        path: subprocess.run(
            ["git", "diff", base, "--", path],
            cwd=repo_root,
            capture_output=True,
            text=True,
        ).stdout[:MAX_DIFF_CHARS]
        for path in files
    }

    phase(f"2. Audit {len(files)} file(s) in parallel (Flash)")
    results = await parallel(
        files,
        lambda path: agent(
            f"Audit this diff for `{path}` (read `{path}` only for surrounding context). "
            "Flag real bugs, missing error handling, or missing tests introduced by this diff only. "
            f"Ignore pre-existing issues outside changed hunks.\n\n```diff\n{diffs[path]}\n```",
            type_name="research",
            model="flash",
            role=f"Audit {path}",
            schema={
                "type": "object",
                "properties": {
                    "severity": {"type": "string", "enum": ["clean", "warning", "blocker"]},
                    "issues": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["severity", "issues"],
            },
        ),
    )

    flagged = [
        {"file": path, **res}
        for path, res in zip(files, results)
        if res["severity"] != "clean"
    ]
    log(f"Audited {len(files)} file(s). Flagged: {len(flagged)}.")
    for item in flagged:
        log(f"[{item['severity'].upper()}] {item['file']}")
        for issue in item["issues"]:
            log(f"  - {issue}")

    if not flagged:
        log("Verdict: SHIP (all audited files clean).")
    else:
        phase("3. Synthesize PR verdict")
        verdict = await agent(
            f"Synthesize these per-file diff audit findings across changed files {files} into one PR verdict. "
            "Drop false positives or pre-existing nits, deduplicate overlap, and note any cross-file risk.\n\n"
            f"Findings:\n{json.dumps(flagged, indent=2)}",
            type_name="research",
            model=verdict_model,
            role="Synthesize PR verdict",
            schema={
                "type": "object",
                "properties": {
                    "verdict": {"type": "string", "enum": ["ship", "ship_with_nits", "block"]},
                    "summary": {"type": "string"},
                    "top_actions": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["verdict", "summary", "top_actions"],
            },
        )
        log(f"Verdict: {verdict['verdict'].upper()}: {verdict['summary']}")
        for action in verdict["top_actions"]:
            log(f"  - {action}")
