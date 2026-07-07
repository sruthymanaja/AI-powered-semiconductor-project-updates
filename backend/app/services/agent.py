from app.services.search import SearchService
from app.services.gemini import GeminiService
from app.services.rag_service import RAGService


class AgentService:

    def __init__(self):
        self.search = SearchService()
        self.gemini = GeminiService()
        self.rag = RAGService()

    def analyze_project(self, project_name: str):

        # STEP 1: Web data
        web_results = self.search.search_project(project_name)

        # STEP 2: RAG data
        rag_context = self.rag.search_context(project_name)

        # STEP 3: Build context
        context = f"""
WEB DATA:
{web_results}

DOCUMENT DATA:
{rag_context}
"""

        # STEP 4: Ask Gemini
        prompt = f"""
You are a semiconductor analyst.

Use both web and internal documents:

{context}

Project: {project_name}

Return JSON:
{{
  "project_name": "...",
  "status": "...",
  "timeline": [],
  "epc": [],
  "designers": [],
  "key_updates": [],
  "confidence": 0-100
}}

Only JSON.
"""

        response = self.gemini.llm.invoke(prompt)

        return response.content