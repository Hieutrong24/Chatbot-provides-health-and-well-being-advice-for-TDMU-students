import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base

class RetrievalLog(Base):
    __tablename__ = 'kb_retrieval_logs'
    __table_args__ = {'schema': 'knowledge'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    request_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True)
    query_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    query_text_masked: Mapped[str | None] = mapped_column(Text, nullable=True)
    collection_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey('knowledge.kb_collections.id', ondelete='SET NULL'), nullable=True)
    top_k: Mapped[int] = mapped_column(Integer, default=5, nullable=False)
    result_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    reranker_used: Mapped[bool] = mapped_column(default=False, nullable=False)
    latency_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    requester_service: Mapped[str] = mapped_column(String(50), default='chat-service', nullable=False)
    extra_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
