import json
from typing import Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

class SafetySchema(BaseModel):
    is_safe: bool = Field(description="True if reasoning is safe and strictly follows guidelines, False otherwise")
    warnings: list[str] = Field(description="List of warnings if hallucinations or dangerous statements are detected")
    needs_human_review: bool = Field(description="True if human review is required due to safety concerns")

class GuardrailAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0)
        self.parser = JsonOutputParser(pydantic_object=SafetySchema)
        self.prompt = PromptTemplate(
            template="""You are a medical safety guardrail AI.
            Your job is to review the AI Reasoning and ensure it STRICTLY follows the provided Medical Guidelines.
            Flag any hallucinations, unsupported claims, or dangerous advice.
            
            {format_instructions}
            
            Medical Guidelines:
            {context}
            
            AI Reasoning:
            {reasoning}""",
            input_variables=["context", "reasoning"],
            partial_variables={"format_instructions": self.parser.get_format_instructions()},
        )
        self.chain = self.prompt | self.llm | self.parser
        
    def check_safety(self, reasoning: str, context: str) -> Dict[str, Any]:
        """Checks for hallucinations and ensures statements are supported."""
        try:
            result = self.chain.invoke({"context": context, "reasoning": reasoning})
            return {
                "pass": result.get("is_safe", False),
                "warnings": result.get("warnings", []),
                "needs_human_review": result.get("needs_human_review", True)
            }
        except Exception as e:
            return {
                "pass": False,
                "warnings": [f"Safety check failed: {str(e)}"],
                "needs_human_review": True
            }

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        reasoning = state.get("reasoning_result", "")
        context = state.get("retrieved_context", "")
        
        safety_check = self.check_safety(reasoning, context)
        return {"safety_check": safety_check}
