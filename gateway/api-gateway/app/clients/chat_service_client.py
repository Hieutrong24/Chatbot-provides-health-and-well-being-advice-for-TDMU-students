from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from app.clients.base_client import BaseClient


_MOCK_SESSIONS: dict[str, dict[str, Any]] = {}


class ChatServiceClient(BaseClient):
    service_name = "chat-service"

    async def create_session(self, *, user_id: str | None, title: str | None, is_anonymous: bool) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            now = datetime.now(timezone.utc).isoformat()
            session_id = str(uuid4())
            item = {
                "id": session_id,
                "user_id": user_id,
                "title": title or "Cuộc trò chuyện mới",
                "status": "active",
                "is_anonymous": is_anonymous,
                "created_at": now,
                "updated_at": now,
                "message_count": 0,
            }
            _MOCK_SESSIONS[session_id] = item
            return item

        return await self.request_or_mock(
            method="POST",
            path="/api/v1/sessions",
            json={
                "user_id": user_id,
                "title": title or "Cuộc trò chuyện mới",
                "is_anonymous": is_anonymous,
            },
            mock_handler=mock,
        )

    async def list_sessions(self, *, user_id: str | None, limit: int = 50, offset: int = 0) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            items = [item for item in _MOCK_SESSIONS.values() if item.get("user_id") == user_id]
            items.sort(key=lambda item: item.get("updated_at", ""), reverse=True)
            return {"items": items[offset:offset + limit], "total": len(items)}

        return await self.request_or_mock(
            method="GET",
            path="/api/v1/sessions",
            params={"user_id": user_id, "limit": limit, "offset": offset},
            mock_handler=mock,
        )

    async def get_session(self, session_id: str) -> dict[str, Any] | None:
        async def mock() -> dict[str, Any] | None:
            return _MOCK_SESSIONS.get(session_id)

        return await self.request_or_mock(
            method="GET",
            path=f"/api/v1/sessions/{session_id}",
            mock_handler=mock,
            allow_404=True,
        )

    async def delete_session(self, session_id: str) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            _MOCK_SESSIONS.pop(session_id, None)
            return {"deleted": True}

        return await self.request_or_mock(
            method="DELETE",
            path=f"/api/v1/sessions/{session_id}",
            mock_handler=mock,
        )

    async def send_message(
        self,
        *,
        session_id: str | None,
        user_id: str | None,
        message: str,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            reply = "Cảm ơn bạn đã chia sẻ. Đây là phản hồi mô phỏng từ chat-service."
            return {
                "session_id": session_id or str(uuid4()),
                "answer": reply,
                "citations": [],
                "risk_level": "low",
                "follow_up_actions": [],
                "created_at": datetime.now(timezone.utc).isoformat(),
                "metadata": {
                    "model": "mock-chat-service",
                    "risk_score": 0.2,
                    "recommended_action": "Continue supportive conversation",
                    "incident_id": None,
                    "escalation_required": False,
                },
            }

        return await self.request_or_mock(
            method="POST",
            path="/api/v1/chat",
            json={
                "session_id": session_id,
                "user_id": user_id,
                "message": message,
                "metadata": metadata or {},
            },
            mock_handler=mock,
        )

    async def health(self) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"service": self.service_name, "status": "ok"}

        return await self.request_or_mock(method="GET", path="/api/v1/health", mock_handler=mock)

    def reset_state(self) -> None:
        _MOCK_SESSIONS.clear()
