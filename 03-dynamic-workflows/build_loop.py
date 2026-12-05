"""Dynamic Workflow: Plan -> Implement -> 3-Way Parallel Flash Review -> Fix Loop.

Do not run directly with `python3`. Invoke via `/run-workflow` in Antigravity App
or CLI, which runs this on Antigravity's bundled Python runtime and injects
`args`, `phase`, `agent`, `parallel`, `log`, and top-level `await`:

    /run-workflow Run 03-dynamic-workflows/build_loop.py with task="Describe your change"
"""

import subprocess
from pathlib import Path

MAX_DIFF_CHARS = 30_000
MAX_FIX_ROUNDS = 2


def run_git(git_args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(
        ["git", *git_args],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(git_args)} failed: {proc.stderr.strip()}")
    return proc


def resolve_repo_root() -> Path:
    proc = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Not inside a git repository: {proc.stderr.strip()}")
    return Path(proc.stdout.strip())


def collect_changes(repo_root: Path) -> str:
    """Gather tracked diffs and newly created untracked files in Python."""
    status = run_git(["status", "--short"], cwd=repo_root).stdout.strip()
    diff = run_git(["diff", "HEAD"], cwd=repo_root, check=False)
    if diff.returncode == 0:
        diff_text = diff.stdout
    else:
        # Unborn HEAD (no commits yet): combine unstaged + staged changes.
        unstaged = run_git(["diff"], cwd=repo_root).stdout
        staged = run_git(["diff", "--cached"], cwd=repo_root).stdout
        diff_text = "\n".join(part for part in (staged, unstaged) if part.strip())

    untracked_raw = run_git(
        ["ls-files", "-z", "--others", "--exclude-standard"], cwd=repo_root
    ).stdout
    untracked = [p for p in untracked_raw.split("\0") if p]

    parts = [f"git status --short:\n{status or '(clean)'}"]
    if diff_text.strip():
        parts.append(f"git diff:\n{diff_text[:MAX_DIFF_CHARS]}")
    for rel in untracked[:10]:
        p = repo_root / rel
        if p.is_file() and p.stat().st_size <= 20_000:
            content = p.read_text(encoding="utf-8", errors="replace")
            parts.append(f"New file {rel}:\n{content}")
    return "\n\n".join(parts)


raw_task = args.get("task", "")
if not isinstance(raw_task, str) or not raw_task.strip():
    raise ValueError('Pass a non-empty string task argument, e.g. task="Add input validation to signup"')
task = raw_task.strip()

plan_model = args.get("plan_model", "inherit")
repo_root = resolve_repo_root()

phase("1. Plan")
# type_name="research" runs a read-only codebase explorer.
plan = await agent(
    f"Explore the repo at {repo_root} read-only and design a minimal plan for: {task}",
    type_name="research",
    model=plan_model,
    role="Architect",
    schema={
        "type": "object",
        "properties": {
            "steps": {"type": "array", "items": {"type": "string"}},
            "test_cmd": {"type": "string"},
        },
        "required": ["steps", "test_cmd"],
    },
)

steps_text = "\n".join(f"- {step}" for step in plan["steps"])
test_cmd = plan["test_cmd"].strip()
test_instruction = f"\nThen run: {test_cmd}" if test_cmd else ""

phase("2. Implement")
# Persistent agent: keeps full implementation context across fix rounds.
builder = agent("You implement plans cleanly and run tests.", role="Builder")
build_summary = await builder(
    f"Task: {task}\n\nImplement this plan:\n{steps_text}{test_instruction}",
    {"type": "string"},
)
log(f"Builder: {build_summary}")

angles = [
    ("Correctness", "Check for logic bugs, edge cases, and missing tests."),
    ("Security", "Check for injection, auth issues, secret leaks, and bad input handling."),
    ("Simplicity", "Check for over-engineering, dead code, or needless abstractions."),
]

for round_num in range(1, MAX_FIX_ROUNDS + 2):
    phase(f"3. Review (round {round_num})")
    changes = collect_changes(repo_root)
    reviews = await parallel(
        angles,
        lambda item: agent(
            f"Task: {task}\n\n{item[1]} Return concrete blockers only.\n\nChanges:\n{changes}",
            type_name="research",
            model="flash",
            role=f"Review: {item[0]}",
            schema={
                "type": "object",
                "properties": {
                    "approved": {"type": "boolean"},
                    "blockers": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["approved", "blockers"],
            },
        ),
    )

    blockers = []
    for i, r in enumerate(reviews):
        label = angles[i][0]
        if r["blockers"]:
            blockers.extend(f"[{label}] {b}" for b in r["blockers"])
        elif not r["approved"]:
            blockers.append(f"[{label}] Reviewer did not approve.")

    if all(r["approved"] for r in reviews) and not blockers:
        log(f"All 3 reviewers approved on round {round_num}.")
        break

    if round_num > MAX_FIX_ROUNDS:
        log(
            f"Stopped after {MAX_FIX_ROUNDS} fix rounds with {len(blockers)} unresolved blocker(s):"
        )
        for blocker in blockers:
            log(f"  - {blocker}")
        break

    phase(f"4. Fix blockers (round {round_num})")
    log(f"Round {round_num} blockers: {len(blockers)}")
    blockers_text = "\n".join(f"- {b}" for b in blockers)
    retest = f" and re-run {test_cmd}" if test_cmd else ""
    fix_summary = await builder(
        f"Fix these review blockers{retest}:\n{blockers_text}",
        {"type": "string"},
    )
    log(f"Builder fix (round {round_num}): {fix_summary}")

del builder
