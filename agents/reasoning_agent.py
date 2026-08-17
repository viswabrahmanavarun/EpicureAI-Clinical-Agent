from typing import Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

class ReasoningAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0.2)
        self.prompt = PromptTemplate(
            template="""You are an expert clinical reasoning AI. 
            Review the patient's clinical notes and the retrieved medical guidelines.
            Provide a likely diagnosis and a clear reasoning process. 
            
            IMPORTANT: Base your reasoning ONLY on the provided Medical Guidelines and Patient Notes.
            
            Medical Guidelines:
            {context}
            
            Patient Notes:
            {text}
            
            Diagnosis and Reasoning:""",
            input_variables=["text", "context"]
        )
        self.chain = self.prompt | self.llm | StrOutputParser()
        
    def reason(self, text: str, context: str) -> str:
        """Uses retrieved evidence and LLM to reason about the patient's condition."""
        try:
            return self.chain.invoke({"text": text, "context": context})
        except Exception as e:
            return f"Reasoning failed: {str(e)}"

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        parsed = state.get("parsed_document", {})
        raw_text = parsed.get("raw_text", "")
        retrieved_context = state.get("retrieved_context", "")
        
        reasoning_result = self.reason(raw_text, retrieved_context)
        return {"reasoning_result": reasoning_result}
