from tavily import TavilyClient
from app.config import settings


class SearchService:

    def __init__(self):
        self.client = TavilyClient(api_key=settings.tavily_api_key)

    def search_project(self, project_name: str):

        query = f"{project_name} semiconductor project status EPC consultants timeline"

        response = self.client.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = []

        for item in response.get("results", []):
            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "snippet": item.get("content")
            })

        return results