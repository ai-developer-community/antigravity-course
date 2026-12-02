"""Dynamic Workflow: Plan -> Implement -> 3-Way Parallel Flash Review -> Fix Loop.

Run inside Antigravity App or CLI:
    /run-workflow Run 03-dynamic-workflows/build_loop.py with task="Describe your change"
"""

task = args.get("task", "Implement the requested change")

phase("1. Plan")
plan = await agent(
    f"Explore the repo read-only and design a minimal plan for: {task}",
    type_name="research",
    model="pro",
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

phase("2. Implement")
builder = agent("You implement plans cleanly and run tests.", role="Builder")
await builder(
    f"Implement this plan:\n{plan['steps']}\nThen run: {plan['test_cmd']}",
    {"type": "string"},
)

angles = [
    ("Correctness", "Check git diff for logic bugs, edge cases, and missing tests."),
    ("Security", "Check git diff for injection, auth issues, secret leaks, and bad input handling."),
    ("Simplicity", "Check git diff for over-engineering, dead code, or needless abstractions."),
]

for round_num in range(1, 3):
    phase(f"3. Review (round {round_num})")
    reviews = await parallel(
        angles,
        lambda item: agent(
            f"{item[1]} Return concrete blockers only.",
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

    blockers = [b for r in reviews for b in r["blockers"]]
    if not blockers:
        log(f"All 3 reviewers approved on round {round_num}.")
        break

    phase(f"4. Fix blockers (round {round_num})")
    log(f"Round {round_num} blockers: {len(blockers)}")
    await builder(
        f"Fix these review blockers and re-run {plan['test_cmd']}:\n{blockers}",
        {"type": "string"},
    )
