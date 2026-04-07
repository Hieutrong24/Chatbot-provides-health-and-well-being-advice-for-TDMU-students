import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base


class IndexingJob(Base):
    __tablename__ = 'kb_indexing_jobs'
    __table_args__ = {'schema': 'knowledge'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    collection_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey('knowledge.kb_collections.id', ondelete='SET NULL'), nullable=True)
    document_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey('knowledge.kb_documents.id', ondelete='SET NULL'), nullable=True, index=True)
    job_type: Mapped[str] = mapped_column(String(20), default='index', nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='queued', nullable=False, index=True)
    requested_by_service: Mapped[str] = mapped_column(String(50), default='knowledge-rag-service', nullable=False)
    items_total: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    processed_chunks: Mapped[int] = mapped_column('items_processed', Integer, default=0, nullable=False)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    metrics: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    document = relationship('Document', back_populates='indexing_jobs')
