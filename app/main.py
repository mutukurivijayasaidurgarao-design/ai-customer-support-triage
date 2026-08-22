from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from app.support_agent import SupportAgent


# Create FastAPI application
app = FastAPI(
    title="AI Support Triage API",
    description="Customer support classification, RAG, and escalation API",
    version="1.0.0",
)


# Locate knowledge_base.json inside the data folder
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = BASE_DIR / "data" / "knowledge_base.json"


# Create SupportAgent once when the API starts
agent = SupportAgent(
    knowledge_base_path=str(KNOWLEDGE_BASE_PATH),
    confidence_threshold=0.25,
)


# Request model
class QueryRequest(BaseModel):
    query: str


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "AI Support Triage API",
    }


# Main support-query endpoint
@app.post("/query")
def query_support(request: QueryRequest):
    return agent.handle_query(request.query)