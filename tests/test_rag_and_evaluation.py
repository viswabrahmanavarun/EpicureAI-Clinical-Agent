from agents.retrieval_agent import RetrievalAgent
from agents.evaluation_agent import EvaluationAgent


def test_retrieval_agent_returns_guidelines_for_pancreatitis():
    agent = RetrievalAgent()
    context = agent.retrieve_guidelines("Amylase 300, Lipase 350, abdominal pain")
    assert "pancreatitis" in context.lower()


def test_evaluation_agent_reports_evidence_and_risk():
    evaluator = EvaluationAgent()
    report = {
        "summary": "Patient likely has acute pancreatitis.",
        "diagnosis": "Acute Pancreatitis",
        "relevant_guidelines": "Guideline: For abnormal Amylase and Lipase, suspect Pancreatitis.",
        "safety_status": True,
        "doctor_review_required": False,
    }
    metrics = evaluator.evaluate(report)

    assert metrics["evidence_coverage"] > 0
    assert metrics["risk_score"] >= 0
    assert "evaluation_summary" in metrics
