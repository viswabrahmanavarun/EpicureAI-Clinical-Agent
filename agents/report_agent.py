import json
from typing import Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

class ReportSchema(BaseModel):
    summary: str = Field(description="A concise summary of the patient's case")
    diagnosis: str = Field(description="The final suspected diagnosis")

class ReportAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0)
        self.parser = JsonOutputParser(pydantic_object=ReportSchema)
        self.prompt = PromptTemplate(
            template="""You are a medical reporting agent. Summarize the following AI reasoning into a clear, concise report.
            
            {format_instructions}
            
            AI Reasoning:
            {reasoning}""",
            input_variables=["reasoning"],
            partial_variables={"format_instructions": self.parser.get_format_instructions()},
        )
        self.chain = self.prompt | self.llm | self.parser
        
    def generate_report(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Generates the final structured report."""
        reasoning = state.get("reasoning_result", "")
        try:
            result = self.chain.invoke({"reasoning": reasoning})
            summary = result.get("summary", "Summary generation failed.")
            diagnosis = result.get("diagnosis", "Unknown")
        except Exception as e:
            summary = f"Error generating report: {str(e)}"
            diagnosis = "Error"
            
        return {
            "summary": summary,
            "diagnosis": diagnosis,
            "relevant_guidelines": state.get("retrieved_context", ""),
            "safety_status": state.get("safety_check", {}).get("pass", False),
            "doctor_review_required": state.get("safety_check", {}).get("needs_human_review", True) or bool(state.get("validation_results", {}).get("missing_fields")),
            "validation_warnings": state.get("validation_results", {}).get("warnings", []),
            "safety_warnings": state.get("safety_check", {}).get("warnings", [])
        }

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        final_report = self.generate_report(state)
        return {"final_report": final_report}
