"""Dynamic Workflow: Parallel Per-File Pre-PR Diff Audit on Flash.

Run inside Antigravity App or CLI:
    /run-workflow Run 03-dynamic-workflows/pr_audit.py
    /run-workflow Run 03-dynamic-workflows/pr_audit.py with base="main"
"""

base = args.get("base", "main")

phase("1. Discover changed files")
files = await agent(
    f"Run `git diff --name-only {base}` and return the list of changed file paths only.",
    type_name="research",
    model="flash",
    role="Discover changed files",
    schema={"type": "array", "items": {"type": "string"}},
)

if not files:
    log(f"No changed files against {base}.")
else:
    phase(f"2. Audit {len(files)} file(s) in parallel")
    results = await parallel(
        files,
        lambda path: agent(
            f"Inspect `git diff {base} -- {path}` and read {path}. "
            "Flag real bugs, missing error handling, or missing tests only.",
            type_name="research",
            model="flash",
            role=f"Audit {path}",
            schema={
                "type": "object",
                "properties": {
                    "file": {"type": "string"},
                    "severity": {"type": "string", "enum": ["clean", "warning", "blocker"]},
                    "issues": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["file", "severity", "issues"],
            },
        ),
    )

    flagged = [r for r in results if r["severity"] != "clean"]
    log(f"Audited {len(results)} files. Flagged: {len(flagged)}.")
    for item in flagged:
        log(f"[{item['severity'].upper()}] {item['file']}: {item['issues']}")
