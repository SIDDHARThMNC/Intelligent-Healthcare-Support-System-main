from fastapi import FastAPI
from backend.routes import ingestion, ml, documents, agents

app = FastAPI(
    title="Intelligent Healthcare Support System",
    description="Multi-agent AI platform for symptom triage, document retrieval, ML prediction, and analytics.",
    version="1.0.0",
)

app.include_router(ingestion.router, prefix="/api/ingest", tags=["ingestion"])
app.include_router(ml.router, prefix="/api/ml", tags=["ml"])
app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Intelligent Healthcare Support System"}
