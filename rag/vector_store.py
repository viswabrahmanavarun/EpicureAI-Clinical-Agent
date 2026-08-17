import os
import glob
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document

class MedicalVectorStore:
    def __init__(self):
        # We initialize the embedding model
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_store = None
        self.initialize_store()

    def initialize_store(self):
        """Loads guidelines from resources/guidelines and initializes FAISS."""
        guidelines_dir = "/Users/varun/Desktop/Mediacal_Agent/resources/guidelines"
        documents = []
        
        # Check if we have any txt files
        for filepath in glob.glob(os.path.join(guidelines_dir, "*.txt")):
            with open(filepath, "r") as f:
                content = f.read()
                # Simple split by double newline for paragraphs/sections
                sections = content.split('\n\n')
                for section in sections:
                    if section.strip():
                        documents.append(Document(page_content=section.strip()))
        
        if documents:
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
        else:
            # Fallback if no files exist yet
            self.vector_store = FAISS.from_texts(["Medical guidelines placeholder"], self.embeddings)

    def search(self, query: str, k: int = 3):
        """Search for relevant medical guidelines."""
        if not self.vector_store:
            return []
        
        docs = self.vector_store.similarity_search(query, k=k)
        return docs

# Global instance
vector_store = MedicalVectorStore()
