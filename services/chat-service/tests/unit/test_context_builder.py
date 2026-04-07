from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.message_repository import MessageRepository
from app.services.context_builder import ContextBuilder


def test_context_builder_returns_history():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    conversation = ConversationRepository(db).create(user_id=None, title="Test", is_anonymous=True)
    MessageRepository(db).create(conversation.id, "user", "xin chào")
    history = ContextBuilder(db).build(conversation.id)
    assert len(history) == 1
    db.close()
