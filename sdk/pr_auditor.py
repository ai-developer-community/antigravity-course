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
    config = LocalAgentConfig(
        system_instructions="You are a pragmatic staff engineer auditing a repository.",
        capabilities=CapabilitiesConfig(enabled_tools=BuiltinTools.read_only()),
        response_schema=AuditReport,
    )

    async with Agent(config) as agent:
        response = await agent.chat(
            "Inspect this repository and return the top risks and quick wins."
        )
        report = await response.structured_output()
        print("Summary:", report["summary"])
        print("Risks:", report["risks"])
        print("Quick wins:", report["quick_wins"])


if __name__ == "__main__":
    asyncio.run(main())
