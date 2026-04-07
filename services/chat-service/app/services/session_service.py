from app.core.exceptions import NotFoundException
from app.repositories.conversation_repository import ConversationRepository


class SessionService:
    def __init__(self, db):
        self.db = db
        self.repository = ConversationRepository(db)

    def create_session(self, payload):
        return self.repository.create(
            user_id=payload.user_id,
            title=getattr(payload, "title", "Cuộc trò chuyện mới"),
            is_anonymous=getattr(payload, "is_anonymous", True),
        )

    def list_sessions(self, limit: int = 20, offset: int = 0):
        items, total = self.repository.list(limit=limit, offset=offset)
        return {"items": items, "total": total}

    def get_session(self, session_id: str):
        session = self.repository.get(session_id)
        if session is None:
            raise NotFoundError("Session not found")
        return session
