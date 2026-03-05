# Agent Template

A production-ready template for building LangChain agents with subagents, state management, and custom tools.

## Prerequisites

| Tool | Version | Install |
|------|---------|---------|
| Python | ≥ 3.12 | [python.org](https://python.org) |
| [uv](https://docs.astral.sh/uv/) | latest | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |

## Quick Start

### 1. Clone and set up environment

```bash
git clone <repo-url>
cd agent-template

cp example.env .env
# Fill in your API keys in .env
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Start the LangGraph backend

```bash
uv run langgraph dev
# Backend API: http://localhost:2024
# LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://localhost:2024
```

### 4. Connect a chat UI

See the [Chat UI](#chat-ui) section below.

## Environment Variables

Copy `.env.example` to `.env` and set the following:

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Yes | [Groq](https://console.groq.com) API key (free tier available) |
| `TAVILY_API_KEY` | Yes | [Tavily](https://tavily.com) API key for web search |
| `LANGCHAIN_TRACING_V2` | No | Set to `true` to enable LangSmith tracing |
| `LANGCHAIN_API_KEY` | No | LangSmith API key |
| `LANGCHAIN_PROJECT` | No | LangSmith project name |

## Chat UI

This template ships **backend-only**. Connect any LangGraph-compatible chat UI to interact with the agent.

### Option A — Hosted Agent Chat UI (zero setup)

1. Open **[agentchat.vercel.app](https://agentchat.vercel.app)**
2. Enter your connection details:
   - **Deployment URL**: `http://localhost:2024`
   - **Graph ID**: `agent` (the key in `langgraph.json`)
   - **LangSmith API key**: optional, only needed for deployed (non-local) agents
3. Start chatting.

### Option B — Run Agent Chat UI locally

```bash
git clone https://github.com/langchain-ai/agent-chat-ui.git
cd agent-chat-ui
pnpm install
pnpm dev
# Open: http://localhost:5173
```

### Option C — LangGraph Studio

While `langgraph dev` is running, open LangGraph Studio at:

```
https://smith.langchain.com/studio/?baseUrl=http://localhost:2024
```

---

## Project Structure

```
agent-template/
├── src/
│   ├── agents/
│   │   ├── agent.py          # Main agent; exports `agent`
│   │   ├── subagents.py      # Research subagent definition
│   │   └── state.py          # AgentState schema (ResearchState)
│   ├── tools/
│   │   ├── web_search.py     # Tavily search and extract tools
│   │   ├── subagents_tools.py  # Tool wrappers that invoke subagents
│   │   └── state_tools.py    # State read/write/clear tools
│   ├── prompts/
│   │   ├── __init__.py       # Prompt loader (reads .md files by name)
│   │   ├── general.md        # Main agent system prompt
│   │   └── research.md       # Research subagent system prompt
│   └── config.py             # Pydantic settings (loads from .env)
├── tests/                    # Pytest test suite
├── langgraph.json            # LangGraph server config
├── pyproject.toml            # Python dependencies and tooling
└── example.env               # Environment variable template
```

## LLM Configuration

The template defaults to **Groq**.

To switch providers, update `src/agents/agent.py` and `src/agents/subagents.py`:

```python
# OpenAI
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4.1", api_key=settings.openai_api_key)

# Anthropic
from langchain_anthropic import ChatAnthropic
llm = ChatAnthropic(model="claude-sonnet-4-6", api_key=settings.anthropic_api_key)
```

## State

The agent uses `ResearchState` (defined in `src/agents/state.py`) which extends `MessagesState` with:

| Field | Type | Description |
|-------|------|-------------|
| `research_topic` | `str` | The current research question or goal |
| `sources` | `list[str]` | URLs collected during research |
| `key_findings` | `list[str]` | Running summary of findings |

Use the tools in `state_tools.py` to read and write this state from within the agent.

## Running Tests

```bash
uv run pytest -v
```

## Development Tips

- **LangSmith Tracing**: set `LANGCHAIN_TRACING_V2=true` and `LANGCHAIN_API_KEY` to send traces to LangSmith for debugging.
- **Adding tools**: add LangChain tools to `src/tools/` and pass them to the appropriate agent in `src/agents/agent.py` or `src/agents/subagents.py`.
- **Adding subagents**: define new agents in `src/agents/subagents.py`, wrap them as tools in `src/tools/subagents_tools.py`, and add them to the `tools` list in `src/agents/agent.py`.
