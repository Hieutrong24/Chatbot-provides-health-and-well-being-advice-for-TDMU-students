import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, Text, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base

class Source(Base):
    __tablename__ = 'kb_sources'
    __table_args__ = {'schema': 'knowledge'}

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid.uuid4()))
    source_name: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    kind: Mapped[str] = mapped_column('source_type', String(30), nullable=False)
    uri: Mapped[str | None] = mapped_column('origin_uri', Text, nullable=True)
    owner_unit: Mapped[str | None] = mapped_column(String(120), nullable=True)
    is_trusted: Mapped[bool] = mapped_column(default=True, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='active', nullable=False)
    extra_metadata: Mapped[dict] = mapped_column('metadata', JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text('NOW()'), nullable=False)

    documents = relationship('Document', back_populates='source')

    @property
    def checksum(self) -> str | None:
        return (self.extra_metadata or {}).get('checksum')

    @checksum.setter
    def checksum(self, value: str | None) -> None:
        metadata = dict(self.extra_metadata or {})
        if value is not None:
            metadata['checksum'] = value
        self.extra_metadata = metadata
