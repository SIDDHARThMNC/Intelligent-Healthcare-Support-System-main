import os
import pickle
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR.parent / "data" / "documents"
VECTOR_STORE_FILE = BASE_DIR / "rag" / "vector_store.pkl"


def build_vector_store():
    docs = []
    names = []
    for path in sorted(DATA_DIR.glob("*.txt")):
        names.append(path.name)
        docs.append(path.read_text(encoding="utf-8"))

    if not docs:
        return {"names": [], "docs": [], "vectorizer": None, "matrix": None}

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(docs)
    store = {"names": names, "docs": docs, "vectorizer": vectorizer, "matrix": matrix}
    with open(VECTOR_STORE_FILE, "wb") as file:
        pickle.dump(store, file)
    return store


def load_vector_store():
    if VECTOR_STORE_FILE.exists():
        with open(VECTOR_STORE_FILE, "rb") as file:
            return pickle.load(file)
    return build_vector_store()


def search_documents(query, top_n=3):
    store = load_vector_store()
    if store.get("matrix") is None:
        return []

    query_vec = store["vectorizer"].transform([query])
    scores = cosine_similarity(query_vec, store["matrix"]).flatten()
    top_indices = scores.argsort()[::-1][:top_n]
    results = []
    for idx in top_indices:
        results.append({
            "document": store["names"][idx],
            "content": store["docs"][idx],
            "score": float(scores[idx]),
        })
    return results
