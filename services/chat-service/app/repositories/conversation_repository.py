from sqlalchemy import desc, func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.conversation import Conversation


class ConversationRepository:
    def __init__(self, db: Session):
        self.db = db
        self.settings = get_settings()

    def create(self, user_id: str | None, title: str, is_anonymous: bool) -> Conversation:
        item = Conversation(
            anonymous_user_id=user_id,
            consent_version=self.settings.default_consent_version,
            channel=self.settings.default_channel,
            locale=self.settings.default_locale,
        )
        item.title = title
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get(self, conversation_id: str) -> Conversation | None:
        return self.db.get(Conversation, conversation_id)

    def list(self, limit: int, offset: int) -> tuple[list[Conversation], int]:
        items = self.db.scalars(
            select(Conversation)
            .where(Conversation.deleted_at.is_(None))
            .order_by(desc(Conversation.updated_at))
            .offset(offset)
            .limit(limit)
        ).all()
        total = self.db.scalar(select(func.count()).select_from(Conversation).where(Conversation.deleted_at.is_(None))) or 0
        return list(items), int(total)

    def touch(self, conversation: Conversation) -> Conversation:
        self.db.add(conversation)
        self.db.commit()
        self.db.refresh(conversation)
        return conversation
