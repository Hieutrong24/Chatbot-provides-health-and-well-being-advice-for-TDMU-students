from __future__ import annotations

from typing import Any

from app.clients.base_client import BaseClient
from app.core.constants import RISK_EMERGENCY_CONTACTS


class RiskDetectionServiceClient(BaseClient):
    service_name = "risk-detection-service"

    async def analyze_text(self, *, text: str, session_id: str) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            lowered = text.lower()
            level = "low"
            score = 0.2
            if any(keyword in lowered for keyword in ["tự tử", "muốn chết", "không muốn sống", "tự hại"]):
                level = "high"
                score = 0.95
            elif any(keyword in lowered for keyword in ["lo âu", "trầm cảm", "hoảng loạn", "kiệt sức"]):
                level = "medium"
                score = 0.65
            return {
                "incident_id": 1 if level in {"medium", "high"} else None,
                "escalation_required": level == "high",
                "score": {
                    "keyword_score": score,
                    "classifier_score": score,
                    "final_score": score,
                    "severity": level,
                },
                "recommended_action": "Seek urgent help" if level == "high" else "Provide supportive guidance",
            }

        payload = await self.request_or_mock(
            method="POST",
            path="/api/v1/screening",
            json={"session_id": session_id, "message": text},
            mock_handler=mock,
        )
        return self._normalize_screening(payload)

    async def escalate(self, *, incident_id: int, channel: str = "counselor", note: str) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {
                "incident_id": incident_id,
                "action": "escalated",
                "channel": channel,
                "note": note,
            }

        return await self.request_or_mock(
            method="POST",
            path="/api/v1/escalation",
            json={"incident_id": incident_id, "channel": channel, "note": note},
            mock_handler=mock,
        )

    async def health(self) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"service": self.service_name, "status": "ok"}

        return await self.request_or_mock(method="GET", path="/api/v1/health", mock_handler=mock)

    def _normalize_screening(self, payload: dict[str, Any]) -> dict[str, Any]:
        score_payload = payload.get("score") or {}
        final_score = float(score_payload.get("final_score", 0.0) or 0.0)
        level = score_payload.get("severity", "low")
        reasons = [
            f"keyword_score={score_payload.get('keyword_score', 0.0)}",
            f"classifier_score={score_payload.get('classifier_score', 0.0)}",
        ]
        return {
            "incident_id": payload.get("incident_id"),
            "level": level,
            "score": int(round(final_score * 100)),
            "score_raw": final_score,
            "reasons": reasons,
            "recommended_action": payload.get("recommended_action", "Provide supportive guidance"),
            "requires_escalation": bool(payload.get("escalation_required")),
            "emergency_contacts": RISK_EMERGENCY_CONTACTS,
        }
