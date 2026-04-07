from fastapi import APIRouter, Depends, status

from app.api.deps import get_document_repository, get_ingestion_service
from app.schemas.document import DocumentCreate, DocumentRead
from app.services.ingestion_service import IngestionService

router = APIRouter()


@router.post('', response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def create_document(payload: DocumentCreate, service: IngestionService = Depends(get_ingestion_service)):
    return service.add_document(
        collection_id=payload.collection_id,
        title=payload.title,
        content=payload.content,
        mime_type=payload.mime_type,
        source_kind=payload.source_kind,
        source_uri=payload.source_uri,
    )
