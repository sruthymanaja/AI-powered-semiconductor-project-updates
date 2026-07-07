from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import settings
from app.utils.json_parser import extract_json


class GeminiService:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=settings.google_api_key,
            temperature=0.2
        )

    def generate_project_summary(self, project_name: str):

        prompt = f"""
        You are a semiconductor industry expert.

        Analyze project: {project_name}

        Return ONLY valid JSON:

        {{
            "project_name": "...",
            "current_status": "...",
            "timeline": ["..."],
            "designers": ["..."],
            "epc": ["..."],
            "key_updates": ["..."],
            "confidence_score": 85
        }}

        No explanations. No markdown.
        """

        response = self.llm.invoke(prompt)

        raw_text = response.content

        parsed = extract_json(raw_text)

        return parsed

    def safe_response(self, project_name: str):
        result = self.generate_project_summary(project_name)

        if result is None:
            return {
                "project_name": project_name,
                "current_status": "Unknown",
                "timeline": [],
                "designers": [],
                "epc": [],
                "key_updates": [],
                "confidence_score": 0
            }

        return result