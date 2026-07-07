from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

from app.config import settings
from app.tools.search_tool import web_search_tool
from app.tools.rag_tool import rag_tool
from app.utils.json_parser import extract_json

SYSTEM_PROMPT = """
You are a semiconductor industry intelligence agent.
Use web_search_tool for latest web updates and rag_tool for internal documents.
Always combine both sources in your final answer.
Return ONLY valid JSON with keys: project_name, current_status, timeline, epc, designers, key_updates, sources, confidence_score.
"""


class LangChainAgentService:

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=settings.google_api_key,
            temperature=0.2
        )

        self.agent = create_agent(
            model=self.llm,
            tools=[web_search_tool, rag_tool],
            system_prompt=SYSTEM_PROMPT,
            debug=False
        )

    def analyze_project(self, project_name: str):
        query = f"Analyze semiconductor project: {project_name}. Return strict JSON only."
        result = self.agent.invoke({"messages": [{"role": "user", "content": query}]})
        last_message = result["messages"][-1]
        # content can be a list of parts or a plain string
        raw = last_message.content
        if isinstance(raw, list):
            raw = " ".join(part.get("text", "") if isinstance(part, dict) else str(part) for part in raw)
        parsed = extract_json(raw)
        return parsed if parsed else {"raw": raw}