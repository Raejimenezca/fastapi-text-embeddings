from fastapi import APIRouter, HTTPException
from models.RequestModel import RequestModel
from services.text_embeddings_service import TEmbeddingsService

router = APIRouter()
tEmbeddingsService = TEmbeddingsService()

@router.post("/embeddings/")
def call_text_embeding(request: RequestModel):
    resp = tEmbeddingsService.call_text_embeddings(request)
    print(resp)
    return resp