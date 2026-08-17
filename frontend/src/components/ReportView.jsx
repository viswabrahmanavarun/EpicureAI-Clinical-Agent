import React from 'react';
import { User, Activity, AlertCircle, FileText, CheckCircle2, XCircle } from 'lucide-react';

export default function ReportView({ data, onReset }) {
  if (!data) return null;
  
  const { summary, diagnosis, relevant_guidelines, safety_status, doctor_review_required, evaluation } = data;

  return (
    <div className="report-view">
      {/* Safety Alert (Guardrail) */}
      <div className={`safety-alert ${safety_status ? 'safe' : 'unsafe'}`}>
        {safety_status ? <CheckCircle2 className="icon" size={24} /> : <XCircle className="icon" size={24} />}
        <div>
          <h3>{safety_status ? "Safety Check Passed" : "Safety Warning: Review Required"}</h3>
          <p>{doctor_review_required ? "Human review is highly recommended due to missing information or potential safety concerns." : "No critical safety issues detected."}</p>
        </div>
      </div>

      {/* RAG Context */}
      <div className="card">
        <div className="card-header">
          <FileText size={20} className="icon" />
          <h2>Retrieved Medical Guidelines</h2>
        </div>
        <div className="card-body">
          <div className="guidelines-text">
            {relevant_guidelines || "No relevant guidelines retrieved from the database."}
          </div>
        </div>
      </div>

      {/* Final Reasoning */}
      <div className="card">
        <div className="card-header">
          <Activity size={20} className="icon" />
          <h2>AI Clinical Assessment</h2>
        </div>
        <div className="card-body kv-list">
          <div className="kv-item">
            <span className="kv-label">Final Diagnosis</span>
            <span className="kv-value">{diagnosis || "N/A"}</span>
          </div>
          <div className="kv-item">
            <span className="kv-label">Clinical Summary & Plan</span>
            <span className="kv-value">{summary || "N/A"}</span>
          </div>
        </div>
      </div>

      {/* Evaluation Data if present */}
      {evaluation && Object.keys(evaluation).length > 0 && (
        <div className="card">
          <div className="card-header">
            <AlertCircle size={20} className="icon" />
            <h2>System Evaluation Metrics</h2>
          </div>
          <div className="card-body">
             <div className="guidelines-text">
               {JSON.stringify(evaluation, null, 2)}
             </div>
          </div>
        </div>
      )}

      <div className="reset-btn-container">
        <button className="btn-primary" onClick={onReset}>
          Process Another Report
        </button>
      </div>
    </div>
  );
}
