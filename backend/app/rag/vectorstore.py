import chromadb


class VectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(path="chroma_db")

        self.collection = self.client.get_or_create_collection(
            name="semiconductor_docs"
        )

    def add_document(self, doc_id: str, text: str, embedding):
        self.collection.add(
            ids=[doc_id],
            documents=[text],
            embeddings=[embedding.tolist()]
        )

    def search(self, query_embedding, top_k=3):

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        return results