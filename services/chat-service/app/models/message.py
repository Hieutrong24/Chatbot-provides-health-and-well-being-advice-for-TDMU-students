import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base


class Message(Base):
    __tablename__ = "chat_messages"
    __table_args__ = {"schema": "chat"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey("chat.chat_sessions.id", ondelete="CASCADE"), index=True)
    message_seq: Mapped[int] = mapped_column(Integer, nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False)
    source: Mapped[str] = mapped_column(String(20), default="user_input", nullable=False)
    content: Mapped[str] = mapped_column("content_text", Text, nullable=False)
    content_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    tokens: Mapped[int | None] = mapped_column("token_count", Integer, nullable=True)
    model_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    latency_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    risk_level_snapshot: Mapped[str] = mapped_column(String(20), default="none", nullable=False)
    is_flagged: Mapped[bool] = mapped_column(default=False, nullable=False)
    extra_metadata: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)

    conversation = relationship("Conversation", back_populates="messages")

    @property
    def conversation_id(self) -> str:
        return self.session_id

    @conversation_id.setter
    def conversation_id(self, value: str) -> None:
        self.session_id = value

    @property
    def sequence_no(self) -> int:
        return self.message_seq
