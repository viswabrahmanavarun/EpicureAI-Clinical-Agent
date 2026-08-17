from typing import TypedDict, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from .parser_agent import ParserAgent
from .validation_agent import ValidationAgent
from .retrieval_agent import RetrievalAgent
from .reasoning_agent import ReasoningAgent
from .guardrail_agent import GuardrailAgent
from .report_agent import ReportAgent

class GraphState(TypedDict):
    file_path: str
    parsed_document: Optional[Dict[str, Any]]
    validation_results: Optional[Dict[str, Any]]
    retrieved_context: Optional[str]
    reasoning_result: Optional[str]
    safety_check: Optional[Dict[str, Any]]
    final_report: Optional[Dict[str, Any]]
    error: Optional[str]

def build_graph():
    workflow = StateGraph(GraphState)
    
    # Initialize agents
    parser = ParserAgent()
    validator = ValidationAgent()
    retriever = RetrievalAgent()
    reasoner = ReasoningAgent()
    guardrail = GuardrailAgent()
    reporter = ReportAgent()
    
    # Add nodes
    workflow.add_node("parser", parser.process)
    workflow.add_node("validator", validator.process)
    workflow.add_node("retriever", retriever.process)
    workflow.add_node("reasoner", reasoner.process)
    workflow.add_node("guardrail", guardrail.process)
    workflow.add_node("reporter", reporter.process)
    
    # Build edges
    workflow.set_entry_point("parser")
    workflow.add_edge("parser", "validator")
    workflow.add_edge("validator", "retriever")
    workflow.add_edge("retriever", "reasoner")
    workflow.add_edge("reasoner", "guardrail")
    workflow.add_edge("guardrail", "reporter")
    workflow.add_edge("reporter", END)
    
    # Compile
    return workflow.compile()
