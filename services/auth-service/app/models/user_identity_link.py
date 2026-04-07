from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDPrimaryKeyMixin


class UserIdentityLink(UUIDPrimaryKeyMixin, Base):
    __tablename__ = 'user_identity_links'
    __table_args__ = {'schema': 'auth'}

    user_id: Mapped[str] = mapped_column(UUID(as_uuid=True), ForeignKey('auth.users.id', ondelete='CASCADE'), nullable=False, unique=True)
    anonymous_user_id: Mapped[str] = mapped_column(UUID(as_uuid=True), nullable=False, unique=True)
    linked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    is_primary: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text('true'))

    user = relationship('User', back_populates='identity_link')
