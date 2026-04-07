from __future__ import annotations

from datetime import datetime
from typing import Any

from app.clients.chat_service_client import ChatServiceClient
from app.core.config import get_settings
from app.core.exceptions import NotFoundError, PolicyViolationError
from app.schemas.chat import ChatMessageRequest


class GatewayChatService:
    def __init__(self):
        settings = get_settings()
        self.client = ChatServiceClient(settings.chat_service_base_url)

    async def create_session(self, subject_id: str, title: str | None = None) -> dict[str, Any]:
        payload = await self.client.create_session(
            user_id=subject_id,
            title=title,
            is_anonymous=subject_id.startswith("anon:"),
        )
        return self._map_session(payload, subject_id)

    async def list_sessions(self, subject_id: str) -> list[dict[str, Any]]:
        payload = await self.client.list_sessions(user_id=subject_id)
        items = payload.get("items", []) if isinstance(payload, dict) else []
        return [self._map_session(item, subject_id) for item in items if self._belongs_to_subject(item, subject_id)]

    async def get_session(self, subject_id: str, session_id: str) -> dict[str, Any]:
        payload = await self.client.get_session(session_id)
        if payload is None or not self._belongs_to_subject(payload, subject_id):
            raise NotFoundError("Session not found")
        return self._map_session(payload, subject_id)

    async def delete_session(self, subject_id: str, session_id: str) -> None:
        await self.get_session(subject_id, session_id)
        await self.client.delete_session(session_id)

    async def send_message(self, subject_id: str, payload: ChatMessageRequest, request_id: str | None) -> dict[str, Any]:
        session_id = payload.session_id
        if session_id:
            await self.get_session(subject_id, session_id)
        else:
            created = await self.create_session(subject_id, title=payload.message[:60])
            session_id = created["id"]

        downstream = await self.client.send_message(
            session_id=session_id,
            user_id=subject_id,
            message=payload.message,
            metadata={"request_id": request_id},
        )
        if downstream.get("session_id") != session_id:
            raise PolicyViolationError("Chat service returned an unexpected session")

        metadata = downstream.get("metadata") or {}
        risk_level = downstream.get("risk_level", "low")
        risk_score_raw = float(metadata.get("risk_score", 0.0) or 0.0)
        created_at = downstream.get("created_at") or datetime.utcnow().isoformat()

        return {
            "session_id": session_id,
            "reply": downstream.get("answer", ""),
            "citations": downstream.get("citations", []),
            "risk": {
                "level": risk_level,
                "score": int(round(risk_score_raw * 100)),
                "requires_escalation": bool(metadata.get("escalation_required", risk_level == "high")),
            },
            "created_at": created_at,
            "metadata": {
                "model": metadata.get("model"),
                "request_id": request_id,
                "recommended_action": metadata.get("recommended_action"),
                "incident_id": metadata.get("incident_id"),
                "follow_up_actions": downstream.get("follow_up_actions", []),
            },
        }

    @staticmethod
    def _belongs_to_subject(payload: dict[str, Any], subject_id: str) -> bool:
        return payload.get("user_id") == subject_id

    @staticmethod
    def _map_session(payload: dict[str, Any], subject_id: str) -> dict[str, Any]:
        created_at = payload.get("created_at")
        updated_at = payload.get("updated_at") or created_at
        return {
            "id": payload.get("id"),
            "subject_id": subject_id,
            "title": payload.get("title", "Cuộc trò chuyện mới"),
            "status": payload.get("status", "active"),
            "created_at": created_at,
            "updated_at": updated_at,
            "message_count": payload.get("message_count", 0),
            "is_anonymous": payload.get("is_anonymous", subject_id.startswith("anon:")),
        }


    def reset_state(self) -> None:
        self.client.reset_state()


gateway_chat_service = GatewayChatService()
