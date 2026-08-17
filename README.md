# EpicureAI: Clinical Decision Support System

An end-to-end multi-agent AI pipeline designed to safely process clinical documents, retrieve grounded medical guidelines, and prevent AI hallucinations using specialized guardrails.

## Screenshots
<p align="center">
  <img src="screenshorts/Reports1.png" width="45%" alt="Dashboard Screenshot 1" />
  <img src="screenshorts/Reports2.png" width="45%" alt="Dashboard Screenshot 2" />
</p>

## Architecture

This project is built using a modern AI engineering stack:
- **Backend**: FastAPI & Python
- **Orchestration**: LangGraph (Multi-Agent State Machine)
- **AI Models**: Google Gemini 3.6 Flash
- **RAG System**: Local HuggingFace Embeddings (`all-MiniLM-L6-v2`) & FAISS Vector Store
- **Frontend**: React (Vite) & Vanilla CSS

## The Multi-Agent Pipeline
Instead of relying on a single LLM prompt, this system orchestrates 5 specialized AI agents:
1. **Parser Agent**: Extracts raw text from patient PDFs.
2. **Validation Agent**: Extracts key clinical variables (Age, Symptoms) and flags missing data.
3. **Retrieval Agent (RAG)**: Dynamically fetches relevant medical guidelines based on patient symptoms.
4. **Reasoning Agent**: Determines a clinical diagnosis based *only* on the retrieved context.
5. **Guardrail Agent**: A strict safety layer that catches ungrounded diagnoses or hallucinations and blocks them from reaching the user.
6. **Report Agent**: Formats the final validated assessment.

## Getting Started

### 1. Backend Setup
```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Add your API Key
echo 'GOOGLE_API_KEY="your_api_key_here"' > .env

# Run the FastAPI server
uvicorn main:app --reload
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### 3. Evaluation Harness
To programmatically test the AI safety guardrails against synthetic adversarial patient cases:
```bash
python evaluation/run_eval.py
```
