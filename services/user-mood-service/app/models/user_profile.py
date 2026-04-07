import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base


class UserProfile(Base):
    __tablename__ = "user_profiles"
    __table_args__ = {"schema": "user_mood"}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    pseudonym_id: Mapped[str] = mapped_column('anonymous_user_id', UUID(as_uuid=False), unique=True, index=True)
    profile_status: Mapped[str] = mapped_column(String(20), default='active', nullable=False)
    platform_last_seen: Mapped[str] = mapped_column(String(20), default='unknown', nullable=False)
    locale: Mapped[str] = mapped_column(String(10), default='vi-VN', nullable=False)
    timezone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    withdrawn_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    profile_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    @property
    def display_name(self) -> str | None:
        return (self.profile_metadata or {}).get('display_name')

    @display_name.setter
    def display_name(self, value: str | None) -> None:
        data = dict(self.profile_metadata or {})
        data['display_name'] = value
        self.profile_metadata = data

    @property
    def age_range(self) -> str | None:
        return (self.profile_metadata or {}).get('age_range')

    @age_range.setter
    def age_range(self, value: str | None) -> None:
        data = dict(self.profile_metadata or {})
        data['age_range'] = value
        self.profile_metadata = data

    @property
    def faculty(self) -> str | None:
        return (self.profile_metadata or {}).get('faculty')

    @faculty.setter
    def faculty(self, value: str | None) -> None:
        data = dict(self.profile_metadata or {})
        data['faculty'] = value
        self.profile_metadata = data

    @property
    def year_of_study(self) -> str | None:
        return (self.profile_metadata or {}).get('year_of_study')

    @year_of_study.setter
    def year_of_study(self, value: str | None) -> None:
        data = dict(self.profile_metadata or {})
        data['year_of_study'] = value
        self.profile_metadata = data

    @property
    def notes(self) -> str | None:
        return (self.profile_metadata or {}).get('notes')

    @notes.setter
    def notes(self, value: str | None) -> None:
        data = dict(self.profile_metadata or {})
        data['notes'] = value
        self.profile_metadata = data

    @property
    def is_active(self) -> bool:
        return self.profile_status == 'active'

    @is_active.setter
    def is_active(self, value: bool) -> None:
        self.profile_status = 'active' if value else 'withdrawn'
