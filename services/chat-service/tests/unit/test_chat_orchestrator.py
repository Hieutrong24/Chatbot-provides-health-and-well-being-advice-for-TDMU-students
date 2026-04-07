from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.services.chat_orchestrator import ChatOrchestrator
from app.schemas.chat import ChatRequest


def test_handle_message_creates_reply():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    reply = ChatOrchestrator(db).handle_message(ChatRequest(message="Mình đang khá lo âu vì thi cử"))
    assert reply.answer
    assert reply.risk_level in {"low", "medium", "high"}
    db.close()
