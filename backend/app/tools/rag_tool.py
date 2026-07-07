from langchain_core.tools import tool
from app.services.rag_service import RAGService

_rag_service = None


def _get_rag_service():
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service


@tool
def rag_tool(query: str) -> str:
    """
    Use this tool to search internal semiconductor documents (PDFs, reports).
    """
    return _get_rag_service().search_context(query)