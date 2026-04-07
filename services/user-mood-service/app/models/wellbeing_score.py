import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Integer, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base


class WellbeingScore(Base):
    __tablename__ = "wellbeing_snapshots"
    __table_args__ = {"schema": "user_mood"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    pseudonym_id: Mapped[str] = mapped_column('anonymous_user_id', UUID(as_uuid=False), index=True)
    source_type: Mapped[str] = mapped_column(String(20), default='combined', nullable=False)
    snapshot_date: Mapped[date] = mapped_column(Date, nullable=False, default=date.today)
    score: Mapped[int] = mapped_column('wellbeing_score', Integer, nullable=False)
    stress_band: Mapped[str | None] = mapped_column(String(20), nullable=True)
    anxiety_band: Mapped[str | None] = mapped_column(String(20), nullable=True)
    mood_trend: Mapped[str | None] = mapped_column(String(20), nullable=True)
    recommendations: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    generated_at: Mapped[datetime] = mapped_column('created_at', DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    @property
    def label(self) -> str | None:
        return self.stress_band

    @label.setter
    def label(self, value: str | None) -> None:
        self.stress_band = value
