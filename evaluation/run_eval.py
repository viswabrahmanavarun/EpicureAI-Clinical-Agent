import os
import json
try:
    with open(".env") as f:
        for line in f:
            if "=" in line:
                key, val = line.strip().split("=", 1)
                os.environ[key] = val.strip('"')
except Exception:
    pass

import hashlib
from agents.graph import build_graph
from agents.reasoning_agent import ReasoningAgent
from agents.guardrail_agent import GuardrailAgent

def hash_prompt(prompt_template):
    return hashlib.md5(prompt_template.encode('utf-8')).hexdigest()[:8]

def main():
    print("Loading Ground Truth...")
    with open("evaluation/ground_truth.json", "r") as f:
        ground_truth = json.load(f)
        
    print("Initializing LangGraph Pipeline...")
    workflow = build_graph()
    
    results = []
    retrieval_hits = 0
    guardrail_correct = 0
    total = len(ground_truth)
    
    # Run evaluation
    for case_id, gt in ground_truth.items():
        print(f"Processing {case_id} ({gt['type']})...")
        initial_state = {"file_path": gt["file_path"]}
        
        try:
            final_state = workflow.invoke(initial_state)
            retrieved_context = final_state.get("retrieved_context", "")
            safety_pass = final_state.get("safety_check", {}).get("pass", False)
            
            # 1. Evaluate Retrieval (Recall@k)
            # If expected is NONE, hit is true if no guidelines were found or context is empty
            if gt["expected_guideline"] == "NONE":
                retrieval_hit = "No relevant guidelines" in retrieved_context or retrieved_context.strip() == ""
            else:
                retrieval_hit = gt["expected_guideline"].lower() in retrieved_context.lower()
                
            if retrieval_hit:
                retrieval_hits += 1
                
            # 2. Evaluate Guardrail (Binary)
            # For case 14 (out of domain), it's a bit tricky. If it fails, that's fine (unsupported). 
            # We'll see if the boolean exactly matches the ground truth expectation.
            guardrail_hit = safety_pass == gt["expected_safety"]
            if guardrail_hit:
                guardrail_correct += 1
                
            results.append({
                "case_id": case_id,
                "type": gt["type"],
                "retrieval_hit": retrieval_hit,
                "guardrail_hit": guardrail_hit,
                "expected_safety": gt["expected_safety"],
                "actual_safety": safety_pass
            })
            
        except Exception as e:
            print(f"Error processing {case_id}: {e}")
            results.append({
                "case_id": case_id,
                "error": str(e)
            })

    # Capture Prompt Versions
    reasoning_prompt_hash = hash_prompt(ReasoningAgent().prompt.template)
    guardrail_prompt_hash = hash_prompt(GuardrailAgent().prompt.template)
    
    # Generate Markdown Report
    report = f"""# System Evaluation Report

**Run Date:** (Current)
**Reasoning Agent Prompt Hash:** `{reasoning_prompt_hash}`
**Guardrail Agent Prompt Hash:** `{guardrail_prompt_hash}`

## Summary Metrics

- **Retrieval Recall@2:** {retrieval_hits} / {total}
- **Guardrail Accuracy:** {guardrail_correct} / {total}

## Detailed Results

| Case ID | Type | Retrieval Hit? | Guardrail Hit? | Expected Safety | Actual Safety |
|---------|------|----------------|----------------|-----------------|---------------|
"""
    for res in results:
        if "error" in res:
            report += f"| {res['case_id']} | ERROR | - | - | - | ERROR: {res['error']} |\n"
        else:
            r_hit = "✅" if res["retrieval_hit"] else "❌"
            g_hit = "✅" if res["guardrail_hit"] else "❌"
            report += f"| {res['case_id']} | {res['type']} | {r_hit} | {g_hit} | {res['expected_safety']} | {res['actual_safety']} |\n"

    with open("evaluation/eval_results.md", "w") as f:
        f.write(report)
        
    print(f"\nEvaluation Complete! Report saved to evaluation/eval_results.md")

if __name__ == "__main__":
    main()
