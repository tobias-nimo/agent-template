# src/tools/web_search.py

import os

from langchain_tavily import TavilyExtract
from langchain_tavily import TavilySearch

from ..config import settings

os.environ["TAVILY_API_KEY"] = settings.tavily_api_key

tavily_search_tool = TavilySearch(
    max_results=5,
    topic="general",
    # include_answer=False,
    # include_raw_content=False,
    # include_images=False,
    # include_image_descriptions=False,
    # search_depth="basic",
    # time_range="day",
    # include_domains=None,
    # exclude_domains=None
)

tavily_extract_tool = TavilyExtract(
    extract_depth="basic",
    include_images=False,
)

tavily_tools = [tavily_search_tool, tavily_extract_tool]
