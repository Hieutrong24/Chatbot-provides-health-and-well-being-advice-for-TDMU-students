import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base


class ConsentRecord(Base):
    __tablename__ = "consent_records"
    __table_args__ = {"schema": "user_mood"}

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    pseudonym_id: Mapped[uuid.UUID] = mapped_column("anonymous_user_id", UUID(as_uuid=True), index=True, nullable=False)
    consent_type: Mapped[str] = mapped_column(String(30), default="privacy", nullable=False)
    consent_version: Mapped[str] = mapped_column(String(30), default="1.0", nullable=False)
    accepted: Mapped[bool] = mapped_column("is_granted", Boolean, default=False, nullable=False)
    granted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    acquisition_method: Mapped[str] = mapped_column(String(20), default="checkbox", nullable=False)
    channel: Mapped[str] = mapped_column(String(20), default="web", nullable=False)
    ip_hash: Mapped[str | None] = mapped_column(String(64), nullable=True)
    user_agent_hash: Mapped[str | None] = mapped_column(String(64), nullable=True)
    evidence: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("NOW()"), nullable=False)

    @property
    def accepted_at(self) -> datetime:
        return self.granted_at

    @property
    def scope(self) -> str:
        return (self.evidence or {}).get("scope", self.consent_type)

    @scope.setter
    def scope(self, value: str | None) -> None:
        evidence = dict(self.evidence or {})
        evidence["scope"] = value or "privacy"
        self.evidence = evidence