import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base



class RiskSignal(Base):
    __tablename__ = "risk_signals"
    __table_args__ = {"schema": "risk"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    screening_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey('risk.risk_screenings.id', ondelete='CASCADE'), index=True)
    rule_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True)
    signal_type: Mapped[str] = mapped_column(String(20), nullable=False)
    signal_label: Mapped[str] = mapped_column(String(100), nullable=False)
    matched_text_masked: Mapped[str | None] = mapped_column(Text, nullable=True)
    score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    position_start: Mapped[int | None] = mapped_column(Integer, nullable=True)
    position_end: Mapped[int | None] = mapped_column(Integer, nullable=True)
    extra_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    screening = relationship('RiskScreening', back_populates='signals')
