from typing import Dict, Any
from rag.vector_store import vector_store

class RetrievalAgent:
    def __init__(self):
        pass
        
    def retrieve_guidelines(self, text: str, symptoms: str) -> str:
        """
        Interfaces with Vector DB to retrieve medical guidelines based on symptoms.
        """
        search_query = symptoms if symptoms else text[:500] # fallback to raw text if no symptoms
        docs = vector_store.search(search_query, k=2)
        
        if not docs:
            return "No relevant guidelines found."
            
        context = "\n\n".join([doc.page_content for doc in docs])
        return context

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        parsed = state.get("parsed_document", {})
        raw_text = parsed.get("raw_text", "")
        symptoms = state.get("validation_results", {}).get("extracted_symptoms", "")
        
        retrieved_context = self.retrieve_guidelines(raw_text, symptoms)
        return {"retrieved_context": retrieved_context}
