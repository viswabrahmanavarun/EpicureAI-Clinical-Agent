import pytest
import os
from agents.graph import build_graph

def test_workflow_end_to_end():
    # Setup mock pdf
    mock_pdf_path = "mock_report.pdf"
    with open(mock_pdf_path, "wb") as f:
        # Just create an empty file, the mock parser will fail or handle it
        f.write(b"%PDF-1.4\n%EOF\n")
        
    try:
        workflow = build_graph()
        initial_state = {"file_path": mock_pdf_path}
        
        # Invoke workflow
        final_state = workflow.invoke(initial_state)
        
        assert "final_report" in final_state
        report = final_state["final_report"]
        assert "summary" in report
        
    finally:
        if os.path.exists(mock_pdf_path):
            os.remove(mock_pdf_path)
