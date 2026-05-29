from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.ml.training import train_model
from backend.ml.prediction import predict
from backend.ml.anomaly import detect_anomalies
from backend.config import MODEL_PATH, PREPROCESSOR_PATH

router = APIRouter()


class SymptomRequest(BaseModel):
    fever: float
    cough: float
    fatigue: float
    chest_pain: float
    age: int


@router.post("/train")
def train():
    result = train_model()
    return {
        "status": "trained",
        "model_path": result["model_path"],
        "preprocessor_path": result["preprocessor_path"],
        "metrics": result["metrics"],
    }


@router.post("/predict")
def predict_diagnosis(request: SymptomRequest):
    if not MODEL_PATH.exists() or not PREPROCESSOR_PATH.exists():
        raise HTTPException(status_code=400, detail="Model artifacts not found. Call /train first.")
    label = predict(request.model_dump())
    return {"diagnosis": label}


@router.get("/anomalies")
def anomalies():
    return {"anomalies": detect_anomalies()}
