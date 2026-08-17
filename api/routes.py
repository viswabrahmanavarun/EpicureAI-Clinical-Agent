import os
import shutil
from typing import Any, Dict

from fastapi import APIRouter, File, UploadFile, HTTPException
from pydantic import BaseModel

from agents.evaluation_agent import EvaluationAgent
from agents.graph import build_graph

router = APIRouter()
workflow = build_graph()
evaluator = EvaluationAgent()


class ReportResponse(BaseModel):
    summary: str
    diagnosis: str
    relevant_guidelines: str
    safety_status: bool
    doctor_review_required: bool
    evaluation: Dict[str, Any]


@router.post("/process-document", response_model=ReportResponse)
async def process_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    file_path = f"/tmp/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        initial_state = {"file_path": file_path}
        final_state = workflow.invoke(initial_state)

        report = final_state.get("final_report", {})
        if not report:
            raise HTTPException(status_code=500, detail="Failed to generate report")

        evaluation = evaluator.evaluate(report)

        return ReportResponse(
            summary=report.get("summary", ""),
            diagnosis=report.get("diagnosis", ""),
            relevant_guidelines=report.get("relevant_guidelines", ""),
            safety_status=report.get("safety_status", False),
            doctor_review_required=report.get("doctor_review_required", True),
            evaluation=evaluation,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
