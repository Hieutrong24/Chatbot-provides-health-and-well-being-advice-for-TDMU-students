from sqlalchemy import func, select

from app.models.message import Message


class MessageRepository:
    def __init__(self, db):
        self.db = db

    def _next_sequence(self, session_id: str) -> int:
        current = self.db.scalar(select(func.max(Message.message_seq)).where(Message.session_id == session_id))
        return int(current or 0) + 1

    def create(self, session_id, role, content, tokens, commit=True):
        msg = Message(
            session_id=session_id,
            role=role,
            content=content,
            tokens=tokens,
            message_seq=self._next_sequence(session_id),
            source="user_input" if role == "user" else "llm",
        )
        self.db.add(msg)
        if commit:
            self.db.commit()
            self.db.refresh(msg)
        else:
            self.db.flush()
        return msg

    def find_duplicate(self, session_id, content):
        stmt = select(Message).where(
            Message.session_id == session_id,
            Message.content == content,
            Message.role == "assistant",
        ).order_by(Message.created_at.desc())
        return self.db.execute(stmt).scalars().first()

    def list_by_conversation(self, conversation_id: str, limit: int = 12):
        stmt = (
            select(Message)
            .where(Message.session_id == conversation_id)
            .order_by(Message.message_seq.desc())
            .limit(limit)
        )
        items = list(self.db.execute(stmt).scalars().all())
        items.reverse()
        return items
