import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base


class Document(Base):
    __tablename__ = 'kb_documents'
    __table_args__ = {'schema': 'knowledge'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    collection_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey('knowledge.kb_collections.id', ondelete='RESTRICT'), nullable=False, index=True)
    source_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey('knowledge.kb_sources.id', ondelete='RESTRICT'), nullable=True, index=True)
    external_document_code: Mapped[str | None] = mapped_column(String(100), nullable=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_type: Mapped[str] = mapped_column(String(30), default='manual', nullable=False)
    status: Mapped[str] = mapped_column('document_status', String(20), default='draft', nullable=False, index=True)
    language_code: Mapped[str] = mapped_column(String(10), default='vi', nullable=False)
    content: Mapped[str] = mapped_column('content_text', Text, nullable=False)
    checksum: Mapped[str] = mapped_column('content_hash', String(64), nullable=False, index=True)
    author_label: Mapped[str | None] = mapped_column(String(120), nullable=True)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    approved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    extra_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    collection = relationship('Collection', back_populates='documents')
    source = relationship('Source', back_populates='documents')
    chunks = relationship('DocumentChunk', back_populates='document')
    indexing_jobs = relationship('IndexingJob', back_populates='document')

    @property
    def mime_type(self) -> str:
        return (self.extra_metadata or {}).get('mime_type', 'text/plain')

    @mime_type.setter
    def mime_type(self, value: str | None) -> None:
        metadata = dict(self.extra_metadata or {})
        metadata['mime_type'] = value or 'text/plain'
        self.extra_metadata = metadata

    @property
    def chunk_count(self) -> int:
        return int((self.extra_metadata or {}).get('chunk_count', 0))

    @chunk_count.setter
    def chunk_count(self, value: int) -> None:
        metadata = dict(self.extra_metadata or {})
        metadata['chunk_count'] = int(value)
        self.extra_metadata = metadata

    @property
    def indexed(self) -> bool:
        return bool((self.extra_metadata or {}).get('indexed', False))

    @indexed.setter
    def indexed(self, value: bool) -> None:
        metadata = dict(self.extra_metadata or {})
        metadata['indexed'] = bool(value)
        self.extra_metadata = metadata
