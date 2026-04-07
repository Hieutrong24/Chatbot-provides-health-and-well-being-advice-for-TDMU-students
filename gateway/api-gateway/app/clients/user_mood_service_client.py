from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.clients.base_client import BaseClient


_MOCK_CONSENTS: dict[str, dict[str, Any]] = {}
_MOCK_MOODS: dict[str, list[dict[str, Any]]] = {}


class UserMoodServiceClient(BaseClient):
    service_name = "user-mood-service"

    async def submit_consent(
        self,
        *,
        pseudonym_id: str,
        accepted: bool,
        consent_version: str,
        scope: str,
    ) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            item = {
                "id": len(_MOCK_CONSENTS) + 1,
                "pseudonym_id": pseudonym_id,
                "consent_version": consent_version,
                "accepted": accepted,
                "scope": scope,
                "accepted_at": datetime.now(timezone.utc).isoformat(),
            }
            _MOCK_CONSENTS[pseudonym_id] = item
            return item

        return await self.request_or_mock(
            method="POST",
            path="/api/v1/consent",
            json={
                "pseudonym_id": pseudonym_id,
                "consent_version": consent_version,
                "accepted": accepted,
                "scope": scope,
            },
            mock_handler=mock,
        )

    async def get_consent(self, pseudonym_id: str) -> dict[str, Any] | None:
        async def mock() -> dict[str, Any] | None:
            return _MOCK_CONSENTS.get(pseudonym_id)

        return await self.request_or_mock(
            method="GET",
            path=f"/api/v1/consent/{pseudonym_id}",
            mock_handler=mock,
            allow_404=True,
        )

    async def submit_mood(
        self,
        *,
        pseudonym_id: str,
        mood_level: int,
        stress_level: int,
        energy_level: int,
        note: str | None,
    ) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            item = {
                "id": sum(len(items) for items in _MOCK_MOODS.values()) + 1,
                "pseudonym_id": pseudonym_id,
                "mood_level": mood_level,
                "stress_level": stress_level,
                "energy_level": energy_level,
                "note": note,
                "created_at": datetime.now(timezone.utc).isoformat(),
            }
            _MOCK_MOODS.setdefault(pseudonym_id, []).append(item)
            return item

        return await self.request_or_mock(
            method="POST",
            path="/api/v1/mood-logs",
            json={
                "pseudonym_id": pseudonym_id,
                "mood_level": mood_level,
                "stress_level": stress_level,
                "energy_level": energy_level,
                "note": note,
            },
            mock_handler=mock,
        )

    async def list_moods(self, pseudonym_id: str) -> list[dict[str, Any]]:
        async def mock() -> list[dict[str, Any]]:
            return list(reversed(_MOCK_MOODS.get(pseudonym_id, [])))

        response = await self.request_or_mock(
            method="GET",
            path=f"/api/v1/mood-logs/{pseudonym_id}",
            mock_handler=mock,
        )
        return response if isinstance(response, list) else []

    async def wellbeing_summary(self, pseudonym_id: str) -> dict[str, Any] | None:
        async def mock() -> dict[str, Any] | None:
            entries = _MOCK_MOODS.get(pseudonym_id, [])
            if not entries:
                return None
            last = entries[-1]
            score = round(((last["mood_level"] + last["energy_level"]) / 2 * 20) - (last["stress_level"] * 5), 2)
            score = max(0.0, min(100.0, score))
            label = "good" if score >= 70 else "moderate" if score >= 40 else "low"
            return {
                "id": len(entries),
                "pseudonym_id": pseudonym_id,
                "score": score,
                "label": label,
                "generated_at": datetime.now(timezone.utc).isoformat(),
            }

        return await self.request_or_mock(
            method="GET",
            path=f"/api/v1/wellbeing/{pseudonym_id}",
            mock_handler=mock,
            allow_404=True,
        )

    async def health(self) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"service": self.service_name, "status": "ok"}

        return await self.request_or_mock(method="GET", path="/api/v1/health", mock_handler=mock)

    def reset_state(self) -> None:
        _MOCK_CONSENTS.clear()
        _MOCK_MOODS.clear()
