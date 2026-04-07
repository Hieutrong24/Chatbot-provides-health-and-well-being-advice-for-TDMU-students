import uuid
from datetime import datetime

from sqlalchemy import DateTime, SmallInteger, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base



class RiskScreening(Base):
    __tablename__ = 'risk_screenings'
    __table_args__ = {'schema': 'risk'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    anonymous_user_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True)
    session_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    message_id: Mapped[str | None] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    screening_source: Mapped[str] = mapped_column(String(20), default='chat_message', nullable=False)
    input_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    input_excerpt_masked: Mapped[str | None] = mapped_column(Text, nullable=True)
    model_version: Mapped[str | None] = mapped_column(String(100), nullable=True)
    rule_bundle_version: Mapped[str | None] = mapped_column(String(50), nullable=True)
    risk_score: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    risk_level: Mapped[str] = mapped_column(String(20), nullable=False)
    confidence_score: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    decision: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    screened_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    signals = relationship('RiskSignal', back_populates='screening')
