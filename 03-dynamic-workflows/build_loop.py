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


def collect_changes() -> str:
    """Gather tracked diffs and newly created untracked files in Python."""
    status = subprocess.run(
        ["git", "status", "--short"], capture_output=True, text=True
    ).stdout.strip()
    diff = subprocess.run(
        ["git", "diff", "HEAD"], capture_output=True, text=True
    )
    if diff.returncode != 0:
        diff = subprocess.run(["git", "diff"], capture_output=True, text=True)

    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
    ).stdout.splitlines()

    parts = [f"git status --short:\n{status or '(clean)'}"]
    if diff.stdout.strip():
        parts.append(f"git diff:\n{diff.stdout[:MAX_DIFF_CHARS]}")
    for rel in untracked[:10]:
        p = Path(rel)
        if p.is_file() and p.stat().st_size <= 20_000:
            content = p.read_text(errors="replace")
            parts.append(f"New file {rel}:\n{content}")
    return "\n\n".join(parts)


task = args.get("task", "").strip()
if not task:
    raise ValueError('Pass a task argument, e.g. task="Add input validation to signup"')

plan_model = args.get("plan_model", "inherit")

phase("1. Plan")
# type_name="research" runs a read-only codebase explorer.
plan = await agent(
    f"Explore the repo read-only and design a minimal plan for: {task}",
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
    changes = collect_changes()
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

    blockers = [
        f"[{angles[i][0]}] {b}"
        for i, r in enumerate(reviews)
        if not r["approved"]
        for b in (r["blockers"] or ["Reviewer did not approve."])
    ]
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
