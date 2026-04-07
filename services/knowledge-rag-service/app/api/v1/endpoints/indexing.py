from fastapi import APIRouter, Depends

from app.api.deps import get_index_pipeline, get_job_repository
from app.core.exceptions import NotFoundException
from app.schemas.indexing import IndexDocumentRequest, IndexDocumentResponse, IndexingJobRead

router = APIRouter()


@router.post('', response_model=IndexDocumentResponse)
def index_document(payload: IndexDocumentRequest, pipeline=Depends(get_index_pipeline)):
    job = pipeline.run(document_id=payload.document_id, chunk_size=payload.chunk_size or 500, chunk_overlap=payload.chunk_overlap or 50)
    return IndexDocumentResponse(job_id=job.id, document_id=job.document_id, status=job.status, processed_chunks=job.processed_chunks)


@router.get('/{job_id}', response_model=IndexingJobRead)
def get_job(job_id: str, repository=Depends(get_job_repository)):
    entity = repository.get_by_id(job_id)
    if entity is None:
        raise NotFoundException('Indexing job not found', code='indexing_job_not_found')
    return entity
