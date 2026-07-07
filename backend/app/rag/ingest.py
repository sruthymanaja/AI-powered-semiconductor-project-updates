from app.rag.loader import PDFLoader
from app.services.rag_service import RAGService
import os


loader = PDFLoader()
rag = RAGService()

folder = "app/documents"

for file in os.listdir(folder):

    if file.endswith(".pdf"):

        text = loader.load_pdf(os.path.join(folder, file))

        rag.add_pdf_text(file, text)

        print(f"Ingested {file}")