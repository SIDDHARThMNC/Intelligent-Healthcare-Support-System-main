from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.database.db import SessionLocal, PatientRecord, init_db

router = APIRouter()
init_db()


class PatientIngestRequest(BaseModel):
    name: str
    age: int
    symptoms: str
    diagnosis: str | None = None
    notes: str | None = None


@router.post("/patient")
def ingest_patient(record: PatientIngestRequest):
    with SessionLocal() as session:
        entity = PatientRecord(
            name=record.name,
            age=record.age,
            symptoms=record.symptoms,
            diagnosis=record.diagnosis,
            notes=record.notes,
        )
        session.add(entity)
        session.commit()
        session.refresh(entity)
    return {"status": "saved", "id": entity.id}


@router.get("/ping")
def ping():
    return {"status": "ready"}
