import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "saved_models"
DATA_DIR = BASE_DIR.parent / "data"

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY", "")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-35-turbo")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./backend.db")
MODEL_PATH = MODEL_DIR / "disease_model.pkl"
PREPROCESSOR_PATH = MODEL_DIR / "preprocessor.pkl"
VECTOR_STORE_PATH = BASE_DIR / "rag" / "vector_store.pkl"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
