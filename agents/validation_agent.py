import json
from typing import Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

class ValidationSchema(BaseModel):
    has_age: bool = Field(description="Whether the patient's age is mentioned")
    has_diagnosis: bool = Field(description="Whether a diagnosis or suspected diagnosis is mentioned")
    has_symptoms: bool = Field(description="Whether symptoms are mentioned")
    missing_fields: list[str] = Field(description="List of critical missing fields (Age, Diagnosis, Symptoms)")
    confidence_score: int = Field(description="Score out of 100 based on completeness of data")
    extracted_symptoms: str = Field(description="A brief summary of extracted symptoms")

class ValidationAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0)
        self.parser = JsonOutputParser(pydantic_object=ValidationSchema)
        self.prompt = PromptTemplate(
            template="You are a medical validation agent. Analyze the clinical text below.\n\n{format_instructions}\n\nText:\n{text}",
            input_variables=["text"],
            partial_variables={"format_instructions": self.parser.get_format_instructions()},
        )
        self.chain = self.prompt | self.llm | self.parser
        
    def validate(self, text: str) -> Dict[str, Any]:
        """Validates if crucial information is present using LLM."""
        try:
            result = self.chain.invoke({"text": text})
            warnings = []
            if result.get("missing_fields"):
                warnings.append(f"Missing essential fields: {', '.join(result['missing_fields'])}")
            
            return {
                "confidence_score": result.get("confidence_score", 0),
                "missing_fields": result.get("missing_fields", []),
                "warnings": warnings,
                "extracted_symptoms": result.get("extracted_symptoms", "")
            }
        except Exception as e:
            return {
                "confidence_score": 0,
                "missing_fields": ["Error during validation"],
                "warnings": [str(e)],
                "extracted_symptoms": ""
            }

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        parsed = state.get("parsed_document", {})
        raw_text = parsed.get("raw_text", "")
        
        validation_results = self.validate(raw_text)
        return {"validation_results": validation_results}
