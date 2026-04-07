from app.core.config import get_settings
from app.repositories.message_repository import MessageRepository
from app.schemas.llm import LLMMessage


class ContextBuilder:
    def __init__(self, db):
        self.db = db
        self.settings = get_settings()
        self.message_repository = MessageRepository(db)

    def build(self, conversation_id: str) -> list[LLMMessage]:
        messages = self.message_repository.list_by_conversation(conversation_id, limit=self.settings.max_context_messages)
        return [LLMMessage(role=item.role, content=item.content) for item in messages]
