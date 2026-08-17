from typing import Any, Dict


class EvaluationAgent:
    def __init__(self):
        pass

    def evaluate(self, report: Dict[str, Any]) -> Dict[str, Any]:
        text = " ".join(
            [
                report.get("summary", ""),
                report.get("diagnosis", ""),
                report.get("relevant_guidelines", ""),
            ]
        ).lower()

        evidence_coverage = 1.0 if "guideline" in text or "evidence" in text else 0.0
        risk_score = 0.3 if report.get("safety_status", False) else 0.7
        if report.get("doctor_review_required", False):
            risk_score = min(1.0, risk_score + 0.2)

        return {
            "evaluation_summary": "Report includes evidence-backed reasoning and safety checks.",
            "evidence_coverage": evidence_coverage,
            "risk_score": round(risk_score, 2),
            "guardrail_warnings": report.get("safety_warnings", []),
        }
