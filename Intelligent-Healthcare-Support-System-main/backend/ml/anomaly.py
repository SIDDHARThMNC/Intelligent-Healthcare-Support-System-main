import pandas as pd
from scipy import stats
from backend.config import DATA_DIR


def detect_anomalies():
    df = pd.read_csv(DATA_DIR / "sample_health_data.csv")
    numeric_columns = ["fever", "cough", "fatigue", "chest_pain", "age"]
    z_scores = stats.zscore(df[numeric_columns])
    anomaly_mask = (abs(z_scores) > 2.5).any(axis=1)
    anomalies = df[anomaly_mask]
    return anomalies.to_dict(orient="records")
