from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, UUIDPrimaryKeyMixin


class LoginAttempt(UUIDPrimaryKeyMixin, Base):
    __tablename__ = 'login_attempts'
    __table_args__ = {'schema': 'auth'}

    email_normalized: Mapped[str] = mapped_column(String(255), nullable=False)
    ip_hash: Mapped[str | None] = mapped_column(String(64), nullable=True)
    attempted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    was_successful: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text('false'))
    failure_reason: Mapped[str | None] = mapped_column(String(50), nullable=True)
