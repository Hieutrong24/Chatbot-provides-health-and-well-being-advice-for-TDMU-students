from datetime import datetime, timezone

from app.clients.knowledge_client import KnowledgeClient
from app.clients.llm_client import LLMClient
from app.clients.risk_client import RiskClient
from app.clients.user_mood_client import UserMoodClient
from app.core.config import get_settings
from app.repositories.message_repository import MessageRepository
from app.schemas.chat import ChatReply, ChatRequest
from app.schemas.session import SessionCreateRequest
from app.services.audit_service import AuditService
from app.services.context_builder import ContextBuilder
from app.services.prompt_service import PromptService
from app.services.response_postprocessor import ResponsePostprocessor
from app.services.session_service import SessionService
from app.utils.token_counter import estimate_tokens


class ChatOrchestrator:
    def __init__(self, db):
        self.db = db
        self.settings = get_settings()
        self.message_repository = MessageRepository(db)
        self.session_service = SessionService(db)
        self.context_builder = ContextBuilder(db)
        self.prompt_service = PromptService()
        self.response_postprocessor = ResponsePostprocessor()
        self.audit_service = AuditService(db)

        self.llm_client = LLMClient()
        self.knowledge_client = KnowledgeClient()
        self.risk_client = RiskClient()
        self.user_mood_client = UserMoodClient()

    def handle_message(self, payload: ChatRequest) -> ChatReply:
        try:
            consent = self.user_mood_client.check_consent(payload.user_id)
            if not consent.get("accepted"):
                raise ValueError("User has not given consent")

            session_id = payload.session_id
            if session_id:
                session = self.session_service.get_session(session_id)
                if session is None:
                    raise ValueError("Session not found")
            else:
                session = self.session_service.create_session(
                    SessionCreateRequest(
                        user_id=payload.user_id,
                        title=(payload.message[:60] or "Cuộc trò chuyện mới"),
                        is_anonymous=bool(payload.user_id and str(payload.user_id).startswith("anon:")),
                    )
                )
                session_id = session.id

            self.message_repository.create(
                conversation_id=session_id,
                role="user",
                content=payload.message,
                tokens=estimate_tokens(payload.message),
                commit=False,
            )

            history = self.context_builder.build(session_id)

            try:
                knowledge = self.knowledge_client.retrieve(payload.message)
            except Exception:
                knowledge = {"summary": "", "citations": []}

            try:
                risk = self.risk_client.screen(payload.message, session_id=session_id)
            except Exception:
                risk = {
                    "risk_level": "unknown",
                    "score": 0.0,
                    "recommended_action": "Risk service unavailable",
                    "incident_id": None,
                    "escalation_required": False,
                }

            try:
                mood_context = self.user_mood_client.get_latest_state(payload.user_id)
            except Exception:
                mood_context = {"summary": ""}

            llm_messages = self.prompt_service.build_messages(
                history=history,
                user_message=(
                    f"{payload.message}\n\n"
                    f"Ngữ cảnh tri thức: {knowledge.get('summary', '')}\n"
                    f"Ngữ cảnh cảm xúc: {mood_context.get('summary', '')}"
                ),
            )

            llm_response = self.llm_client.generate(
                llm_messages,
                risk_level=risk["risk_level"],
                citations=knowledge.get("citations", []),
            )

            answer = self.response_postprocessor.clean(llm_response.answer)

            self.message_repository.create(
                conversation_id=session_id,
                role="assistant",
                content=answer,
                tokens=llm_response.usage_tokens,
                commit=False,
            )

            escalation_result = None
            if risk.get("risk_level") == "high" and risk.get("incident_id"):
                try:
                    escalation_result = self.risk_client.trigger_escalation(
                        incident_id=risk["incident_id"],
                        note="Auto escalation from chat-service after high-risk screening",
                    )
                except Exception:
                    escalation_result = None

            self.session_service.touch_session(session_id)
            self.audit_service.log(
                event="chat.message_processed",
                user_id=payload.user_id,
                session_id=session_id,
                risk_level=risk["risk_level"],
            )

            self.db.commit()

            return ChatReply(
                session_id=session_id,
                answer=answer,
                citations=knowledge.get("citations", []),
                risk_level=risk["risk_level"],
                follow_up_actions=self.response_postprocessor.actions_from_risk(risk["risk_level"]),
                created_at=datetime.now(timezone.utc),
                metadata={
                    "model": self.settings.llm_model,
                    "risk_score": risk.get("score", 0.0),
                    "recommended_action": risk.get("recommended_action"),
                    "incident_id": risk.get("incident_id"),
                    "escalation_required": risk.get("escalation_required", False),
                    "escalation": escalation_result,
                    "wellbeing_label": mood_context.get("label"),
                },
            )
        except Exception:
            self.db.rollback()
            raise
