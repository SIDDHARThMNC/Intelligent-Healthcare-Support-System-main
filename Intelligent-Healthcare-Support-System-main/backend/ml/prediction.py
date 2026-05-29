import joblib
import pandas as pd
from backend.config import MODEL_PATH, PREPROCESSOR_PATH


def predict(datum):
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
    encoder = preprocessor.get("encoder")
    X = pd.DataFrame([
        {
            "fever": float(datum.get("fever", 0)),
            "cough": float(datum.get("cough", 0)),
            "fatigue": float(datum.get("fatigue", 0)),
            "chest_pain": float(datum.get("chest_pain", 0)),
            "age": float(datum.get("age", 0)),
        }
    ])
    encoded = model.predict(X)
    label = encoder.inverse_transform(encoded)
    return label[0]
