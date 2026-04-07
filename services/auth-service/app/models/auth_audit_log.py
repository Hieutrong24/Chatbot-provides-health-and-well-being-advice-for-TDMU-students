from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, UUIDPrimaryKeyMixin


class AuthAuditLog(UUIDPrimaryKeyMixin, Base):
    __tablename__ = 'auth_audit_logs'
    __table_args__ = {'schema': 'auth'}

    user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=True), ForeignKey('auth.users.id', ondelete='SET NULL'), nullable=True)
    anonymous_user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    event_type: Mapped[str] = mapped_column(String(30), nullable=False)
    event_status: Mapped[str] = mapped_column(String(20), nullable=False)
    request_id: Mapped[str | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    ip_hash: Mapped[str | None] = mapped_column(String(64), nullable=True)
    user_agent_hash: Mapped[str | None] = mapped_column(String(64), nullable=True)
    details: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict, server_default=text("'{}'::jsonb"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
