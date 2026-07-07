from app.rag.retriever import RAGRetriever


class RAGService:

    def __init__(self):
        self.rag = RAGRetriever()

    def add_pdf_text(self, doc_id: str, text: str):
        self.rag.ingest_document(doc_id, text)

    def search_context(self, query: str):
        results = self.rag.search(query)

        docs = results.get("documents", [[]])[0]
        if not docs:
            return "No relevant internal documents found."

        return "\n---\n".join(docs)