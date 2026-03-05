# src/agents/state.py

from langgraph.graph import MessagesState

class ResearchState(MessagesState):
    """
    State for a web research agent.

    Extends MessagesState with three fields:
    - research_topic: the question or goal for the session
    - sources: URLs collected during research (deduped)
    - key_findings: a running plain-text summary of findings
    """
    research_topic: str
    sources: list[str]
    key_findings: list[str]