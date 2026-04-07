from app.repositories.feedback_repository import FeedbackRepository
from app.schemas.feedback import FeedbackCreateRequest, FeedbackResponse


class FeedbackService:
    def __init__(self, db):
        self.repository = FeedbackRepository(db)

    def create_feedback(self, payload: FeedbackCreateRequest) -> FeedbackResponse:
        item = self.repository.create(payload.conversation_id, payload.rating, payload.comment)
        return FeedbackResponse.model_validate(item)
