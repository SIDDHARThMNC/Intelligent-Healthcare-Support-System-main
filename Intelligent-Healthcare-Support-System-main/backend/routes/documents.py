from fastapi import APIRouter
from pydantic import BaseModel
from backend.rag.rag_service import search_documents

router = APIRouter()


class SearchRequest(BaseModel):
    query: str


@router.post("/search")
def search(request: SearchRequest):
    results = search_documents(request.query, top_n=4)
    return {"query": request.query, "results": results}
