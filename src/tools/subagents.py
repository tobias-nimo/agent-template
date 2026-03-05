# src/tools/subagents.py

from langchain.messages import HumanMessage
from langchain.tools import tool

from ..agents.subagents import research_agent


@tool(parse_docstring=True)
def web_research(query: str) -> str:
    """Performs precise, in-depth web research and returns structured, reliable findings.

    Args:
        query: The search query to research.
    """

    response = research_agent.invoke(
        {"messages": [HumanMessage(content=f"Search Query: {query}")]}
    )

    return response["messages"][-1].content

subagents = [web_research]
