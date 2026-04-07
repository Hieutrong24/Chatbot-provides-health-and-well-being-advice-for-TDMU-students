import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base


class EscalationLog(Base):
    __tablename__ = "escalation_logs"
    __table_args__ = {"schema": "risk"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    incident_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey('risk.risk_incidents.id', ondelete='CASCADE'), index=True)
    channel: Mapped[str] = mapped_column('escalation_channel', String(30), nullable=False)
    destination_code: Mapped[str] = mapped_column(String(100), nullable=False, default='tdmu_support')
    message_template_version: Mapped[str | None] = mapped_column(String(30), nullable=True)
    escalation_status: Mapped[str] = mapped_column(String(20), default='pending', nullable=False)
    payload: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    acknowledged_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    failure_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    @property
    def action(self) -> str:
        return self.escalation_status

    @action.setter
    def action(self, value: str) -> None:
        self.escalation_status = value

    @property
    def note(self) -> str:
        return (self.payload or {}).get('note', '')

    @note.setter
    def note(self, value: str) -> None:
        payload = dict(self.payload or {})
        payload['note'] = value
        self.payload = payload
