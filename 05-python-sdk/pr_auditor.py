"""Minimal Antigravity Python SDK example: read-only structured codebase audit.

Requires GEMINI_API_KEY (or vertex=True / LiteRTAgentConfig for local models).
Does not use consumer Google AI Pro/Ultra subscription quota.
"""

import asyncio
import pydantic
from google.antigravity import Agent, CapabilitiesConfig, LocalAgentConfig
from google.antigravity.types import BuiltinTools


class AuditReport(pydantic.BaseModel):
    summary: str
    risks: list[str]
    quick_wins: list[str]


async def main() -> None:
    # LocalAgentConfig runs local coding tools in cwd against Gemini API.
    # For offline local models, use LiteRTAgentConfig or LocalOpenAIAgentConfig.
    config = LocalAgentConfig(
        system_instructions="You are a pragmatic staff engineer auditing a repository.",
        capabilities=CapabilitiesConfig(
            enabled_tools=BuiltinTools.read_only()
            + [BuiltinTools.LIST_DIR, BuiltinTools.FIND_FILE, BuiltinTools.SEARCH_DIR]
        ),
        response_schema=AuditReport,
    )

    async with Agent(config) as agent:
        response = await agent.chat(
            "Inspect this repository and return the top risks and quick wins."
        )
        # structured_output() returns a dict matching AuditReport (or None).
        report = await response.structured_output()
        if not report:
            raise RuntimeError(f"No structured output returned: {await response.text()}")
        print("Summary:", report["summary"])
        print("Risks:", report["risks"])
        print("Quick wins:", report["quick_wins"])


if __name__ == "__main__":
    asyncio.run(main())
