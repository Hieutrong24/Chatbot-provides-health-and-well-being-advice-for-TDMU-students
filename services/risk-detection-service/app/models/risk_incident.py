import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base



class RiskIncident(Base):
    __tablename__ = "risk_incidents"
    __table_args__ = {"schema": "risk"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    anonymous_user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True)
    session_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    trigger_screening_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey('risk.risk_screenings.id', ondelete='RESTRICT'), nullable=False)
    latest_screening_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), ForeignKey('risk.risk_screenings.id', ondelete='SET NULL'), nullable=True)
    incident_type: Mapped[str] = mapped_column(String(30), default='distress_general', nullable=False)
    highest_risk_level: Mapped[str] = mapped_column(String(20), nullable=False)
    incident_status: Mapped[str] = mapped_column(String(20), default='open', nullable=False)
    resolution_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    first_detected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    last_detected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    @property
    def severity(self) -> str:
        return self.highest_risk_level

    @severity.setter
    def severity(self, value: str) -> None:
        self.highest_risk_level = value

    @property
    def status(self) -> str:
        return self.incident_status

    @status.setter
    def status(self, value: str) -> None:
        self.incident_status = value

    @property
    def summary(self) -> str | None:
        return self.resolution_note

    @summary.setter
    def summary(self, value: str | None) -> None:
        self.resolution_note = value
