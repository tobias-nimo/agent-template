# src/agents/subagents.py

from langchain.agents import create_agent
from langchain_groq import ChatGroq

from ..config import settings
from ..prompts import prompts
from ..tools.web_search import tavily_tools

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=settings.groq_api_key,
)

research_agent = create_agent(
    model=llm,
    tools=tavily_tools,
    system_prompt=prompts.get("research"),
)