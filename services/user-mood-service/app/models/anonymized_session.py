from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base
from app.utils.date_utils import utcnow


class AnonymizedSession(Base):
    __tablename__ = "anonymized_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    pseudonym_id: Mapped[str] = mapped_column(String(64), index=True)
    original_session_ref: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    masked_payload: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)