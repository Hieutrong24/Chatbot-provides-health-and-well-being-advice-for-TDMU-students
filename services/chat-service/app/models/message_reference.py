import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base


class MessageReference(Base):
    __tablename__ = "message_references"
    __table_args__ = {"schema": "chat"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    message_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey("chat.chat_messages.id", ondelete="CASCADE"), index=True)
    document_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    chunk_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    citation_label: Mapped[str | None] = mapped_column(String(50), nullable=True)
    relevance_score: Mapped[float | None] = mapped_column(nullable=True)
    extra_metadata: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
