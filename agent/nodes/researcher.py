import os
from typing import List
from tavily import TavilyClient
from agent.state import AgentState

def research_trends(state: AgentState) -> dict:
    """
    Calls Tavily Search API to fetch the top 5 recent AI news items.
    """
    print("--- RESEARCHING TRENDS ---")
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    # Search for latest AI tools and trends
    query = "latest AI tools and trends for developers and students 2024 2025"
    search_result = tavily.search(query=query, search_depth="advanced", max_results=5)
    
    return {"raw_trends": search_result.get("results", [])}
