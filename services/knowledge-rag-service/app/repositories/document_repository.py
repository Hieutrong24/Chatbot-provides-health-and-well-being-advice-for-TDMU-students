from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.source import Source


class DocumentRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_source(self, *, kind: str, uri: str | None, checksum: str) -> Source | None:
        stmt = select(Source).where(Source.kind == kind, Source.uri == uri)
        source = self.db.scalar(stmt)
        if source is not None and source.checksum == checksum:
            return source
        return source

    def create_source(self, *, kind: str, uri: str | None, checksum: str) -> Source:
        source_name = uri or f'{kind}:{checksum[:12]}'
        source = Source(source_name=source_name, kind=kind, uri=uri)
        source.checksum = checksum
        self.db.add(source)
        self.db.flush()
        self.db.refresh(source)
        return source

    def create(self, **kwargs) -> Document:
        entity = Document(**kwargs)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def get_by_id(self, document_id: str) -> Document | None:
        return self.db.get(Document, document_id)

    def get_by_checksum_in_collection(self, collection_id: str, checksum: str) -> Document | None:
        stmt = select(Document).where(Document.collection_id == collection_id, Document.checksum == checksum)
        return self.db.scalar(stmt)

    def list_by_collection(self, collection_id: str) -> list[Document]:
        stmt = select(Document).where(Document.collection_id == collection_id).order_by(Document.created_at.desc())
        return list(self.db.scalars(stmt).all())

    def update(self, entity: Document, **kwargs) -> Document:
        for key, value in kwargs.items():
            setattr(entity, key, value)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity
