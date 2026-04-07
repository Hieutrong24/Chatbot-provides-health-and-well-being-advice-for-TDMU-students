from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.indexing_job import IndexingJob


class IndexingJobRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, *, document_id: str, status: str = 'pending', error_message: str | None = None, processed_chunks: int = 0) -> IndexingJob:
        entity = IndexingJob(document_id=document_id, status=status, error_message=error_message, processed_chunks=processed_chunks)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def get_by_id(self, job_id: str) -> IndexingJob | None:
        return self.db.get(IndexingJob, job_id)

    def list_by_document(self, document_id: str) -> list[IndexingJob]:
        stmt = select(IndexingJob).where(IndexingJob.document_id == document_id).order_by(IndexingJob.created_at.desc())
        return list(self.db.scalars(stmt).all())

    def update(self, entity: IndexingJob, **kwargs) -> IndexingJob:
        for key, value in kwargs.items():
            setattr(entity, key, value)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity
