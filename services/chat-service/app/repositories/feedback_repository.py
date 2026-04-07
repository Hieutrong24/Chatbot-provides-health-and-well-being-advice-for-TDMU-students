from sqlalchemy.orm import Session

from app.models.feedback import Feedback
from app.repositories.conversation_repository import ConversationRepository


class FeedbackRepository:
    def __init__(self, db: Session):
        self.db = db
        self.conversation_repository = ConversationRepository(db)

    def create(self, conversation_id: str, rating: int, comment: str | None) -> Feedback:
        conversation = self.conversation_repository.get(conversation_id)
        item = Feedback(
            conversation_id=conversation_id,
            anonymous_user_id=conversation.anonymous_user_id if conversation else None,
            feedback_type="session",
            rating=rating,
            comment=comment,
            is_helpful=rating >= 4,
        )
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item
