# src/agents/agent.py

#from langchain.agents.middleware import SummarizationMiddleware
from langchain.agents.middleware import ContextEditingMiddleware, ClearToolUsesEdit
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from ..tools.subagents import subagents
from ..tools.state_tools import state_tools
from .state import ResearchState
from ..config import settings
from ..prompts import prompts

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=settings.groq_api_key,
    )

#summarizer = SummarizationMiddleware(
#    model=llm,
#    trigger=("tokens", 4000),  # Amount of tokens we allow the conversation to grow to until we start summarizing
#    keep=("messages", 1)       # Number of messages to keep after summarizing
#    )

trim_tools = ContextEditingMiddleware(
            edits=[
                ClearToolUsesEdit(
                    trigger=10000, # Token count that triggers the edit. When the conversation exceeds this token count, older tool outputs will be cleared.
                    keep=1,
                ),
            ],
        )

tools = subagents + state_tools

agent = create_agent(
    # Model + system prompt
    model=llm,
    system_prompt=prompts.get("general"),

    # Memory + State
    state_schema=ResearchState,
    #checkpointer=InMemorySaver(), # Checkpointer is REQUIRED for memory persistance!
    # But LangGraph API platform manages persistence - No checkpointer needed.

    # Tools + Middleware
    tools=tools,
    middleware=[trim_tools],

    # Debug mode
    debug=settings.debug,
    )
