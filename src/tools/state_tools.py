# src/tools/state_tools.py

from langchain.messages import ToolMessage
from langchain.tools import tool, ToolRuntime
from langgraph.types import Command


@tool
def get_state(runtime: ToolRuntime) -> dict:
    """Read the current research state — topic, sources, and findings."""
    state = runtime.state

    return {
        "research_topic": state.get("research_topic", ""),
        "sources": state.get("sources", []),
        "findings": state.get("key_findings", []),
    }

@tool(parse_docstring=True)
def set_research_topic(
    runtime: ToolRuntime,
    research_topic: str,
) -> Command:
    """Set the research topic in the research state.

    Args:
        research_topic: The topic to research.
    """

    return Command(
        update={
            "research_topic": research_topic,
            "messages": [ToolMessage(
                content=f"Research topic set in state.",
                tool_call_id=runtime.tool_call_id,
            )]
        }
    )

@tool(parse_docstring=True)
def update_state(
    runtime: ToolRuntime,
    sources: list[str] | None = None,
    findings: list[str] | None = None,
) -> Command:
    """Add sources and/or findings to the research state.

    Args:
        sources: List of source URLs or references to add.
        findings: List of key findings to add.
    """
    state = runtime.state
    patch = {}

    if sources:
        existing = set(state.get("sources", []))
        patch["sources"] = list(existing | set(sources))
    if findings:
        existing = state.get("key_findings", [])
        patch["key_findings"] = existing + findings

    return Command(
        update={
            **patch,
            "messages": [ToolMessage(
                content=f"State updated: {len(sources or [])} source(s) and {len(findings or [])} finding(s) added.",
                tool_call_id=runtime.tool_call_id,
            )]
        }
    )


@tool
def clean_state(runtime: ToolRuntime) -> Command:
    """Reset the research state, clearing all sources and findings."""
    return Command(
        update={
            "research_topic": "",
            "sources": [],
            "key_findings": [],
            "messages": [ToolMessage(
                content="State cleared.",
                tool_call_id=runtime.tool_call_id,
            )]
        }
    )


state_tools = [set_research_topic, get_state, update_state, clean_state]
