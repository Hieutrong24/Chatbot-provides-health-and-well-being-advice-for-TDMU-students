from fastapi import APIRouter, Depends

from app.api.deps import get_retrieve_pipeline
from app.schemas.retrieval import RetrievalRequest, RetrievalResponse

router = APIRouter()


@router.post('', response_model=RetrievalResponse)
def retrieve(payload: RetrievalRequest, pipeline=Depends(get_retrieve_pipeline)):
    results = pipeline.run(query=payload.query, collection_slug=payload.collection_slug, top_k=payload.top_k or 5)
    return RetrievalResponse(query=payload.query, results=results)
