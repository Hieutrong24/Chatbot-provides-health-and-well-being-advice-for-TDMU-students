import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, SmallInteger, Text, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base

class Feedback(Base):
    __tablename__ = "chat_feedback"
    __table_args__ = {"schema": "chat"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    conversation_id: Mapped[str] = mapped_column("session_id", UUID(as_uuid=False), ForeignKey("chat.chat_sessions.id", ondelete="CASCADE"), index=True)
    message_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey("chat.chat_messages.id", ondelete="SET NULL"), nullable=True)
    anonymous_user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    feedback_type: Mapped[str] = mapped_column(nullable=False, default="session")
    rating: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    is_helpful: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    comment: Mapped[str | None] = mapped_column("comment_text", Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)

    conversation = relationship("Conversation", back_populates="feedbacks")
