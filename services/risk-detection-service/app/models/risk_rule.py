import uuid
from datetime import datetime

from sqlalchemy import DateTime, SmallInteger, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base



class RiskRule(Base):
    __tablename__ = 'risk_rules'
    __table_args__ = {'schema': 'risk'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    rule_code: Mapped[str] = mapped_column(String(50), nullable=False)
    rule_name: Mapped[str] = mapped_column(String(150), nullable=False)
    category: Mapped[str] = mapped_column(String(30), nullable=False)
    detector_type: Mapped[str] = mapped_column(String(20), nullable=False)
    pattern_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    threshold_score: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    severity_weight: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    action_policy: Mapped[str] = mapped_column(String(30), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='active', nullable=False)
    version: Mapped[str] = mapped_column(String(20), nullable=False)
    extra_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
