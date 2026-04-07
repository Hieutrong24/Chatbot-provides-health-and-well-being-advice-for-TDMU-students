import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base


class Conversation(Base):
    __tablename__ = "chat_sessions"
    __table_args__ = {"schema": "chat"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    anonymous_user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    consent_version: Mapped[str] = mapped_column(String(30), default="2025.12", nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="active", nullable=False)
    channel: Mapped[str] = mapped_column(String(20), default="web", nullable=False)
    locale: Mapped[str] = mapped_column(String(10), default="vi-VN", nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
    last_message_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    end_reason: Mapped[str | None] = mapped_column(String(30), nullable=True)
    risk_level_snapshot: Mapped[str] = mapped_column(String(20), default="none", nullable=False)
    extra_metadata: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")
    feedbacks = relationship("Feedback", back_populates="conversation", cascade="all, delete-orphan")

    @property
    def user_id(self) -> str | None:
        return self.anonymous_user_id

    @user_id.setter
    def user_id(self, value: str | None) -> None:
        self.anonymous_user_id = value

    @property
    def title(self) -> str:
        return self.extra_metadata.get("title", "Cuộc trò chuyện mới")

    @title.setter
    def title(self, value: str | None) -> None:
        metadata = dict(self.extra_metadata or {})
        metadata["title"] = value or "Cuộc trò chuyện mới"
        self.extra_metadata = metadata

    @property
    def is_anonymous(self) -> bool:
        return True
