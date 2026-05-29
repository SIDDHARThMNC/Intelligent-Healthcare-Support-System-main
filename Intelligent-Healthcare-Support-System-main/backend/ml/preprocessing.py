import pandas as pd
from sklearn.preprocessing import LabelEncoder
from backend.config import DATA_DIR


def load_health_data():
    csv_path = DATA_DIR / "sample_health_data.csv"
    df = pd.read_csv(csv_path)
    return df


def build_features(df):
    features = ["fever", "cough", "fatigue", "chest_pain", "age"]
    X = df[features].astype(float)
    y = df["diagnosis"].astype(str)
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)
    return X, y_encoded, encoder
