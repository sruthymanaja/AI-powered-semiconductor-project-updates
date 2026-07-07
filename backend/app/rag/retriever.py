from app.rag.embeddings import EmbeddingService
from app.rag.vectorstore import VectorStore


class RAGRetriever:

    def __init__(self):
        self.embedder = EmbeddingService()
        self.vectorstore = VectorStore()

    def ingest_document(self, doc_id: str, text: str):

        chunks = self.chunk_text(text)

        for i, chunk in enumerate(chunks):

            embedding = self.embedder.embed(chunk)

            self.vectorstore.add_document(
                doc_id=f"{doc_id}_{i}",
                text=chunk,
                embedding=embedding
            )

    def search(self, query: str):

        query_embedding = self.embedder.embed(query)

        results = self.vectorstore.search(query_embedding)

        return results

    def chunk_text(self, text: str, chunk_size=500):

        words = text.split()

        chunks = []

        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)

        return chunks