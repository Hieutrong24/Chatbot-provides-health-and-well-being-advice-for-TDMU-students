from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk


class ChunkRepository:
    def __init__(self, db: Session):
        self.db = db

    def bulk_create(self, chunks: list[dict]) -> list[DocumentChunk]:
        entities = [DocumentChunk(**chunk) for chunk in chunks]
        self.db.add_all(entities)
        self.db.flush()
        return entities

    def list_by_document(self, document_id: str) -> list[DocumentChunk]:
        stmt = select(DocumentChunk).where(DocumentChunk.document_id == document_id).order_by(DocumentChunk.chunk_index.asc())
        return list(self.db.scalars(stmt).all())

    def delete_by_document(self, document_id: str) -> None:
        self.db.execute(delete(DocumentChunk).where(DocumentChunk.document_id == document_id))
        self.db.flush()
