from langchain_core.tools import tool
from app.services.search import SearchService


@tool
def web_search_tool(query: str) -> str:
    """
    Use this tool to get real-time semiconductor project updates from the web.
    """
    results = SearchService().search_project(query)

    return "\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}\n---"
        for r in results
    ) or "No results found."