from __future__ import annotations

from typing import Any

from app.clients.user_mood_service_client import UserMoodServiceClient
from app.core.config import get_settings


class GatewayMoodService:
    def __init__(self):
        settings = get_settings()
        self.client = UserMoodServiceClient(settings.user_mood_service_base_url)

    async def submit_entry(self, subject_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        mood_level, stress_level, energy_level, note = self._normalize_input(payload)
        item = await self.client.submit_mood(
            pseudonym_id=subject_id,
            mood_level=mood_level,
            stress_level=stress_level,
            energy_level=energy_level,
            note=note,
        )
        return self._map_entry(item)

    async def list_entries(self, subject_id: str) -> list[dict[str, Any]]:
        items = await self.client.list_moods(subject_id)
        return [self._map_entry(item) for item in items]

    async def wellbeing_summary(self, subject_id: str) -> dict[str, Any]:
        summary = await self.client.wellbeing_summary(subject_id)
        if summary is None:
            return {
                "subject_id": subject_id,
                "score": 0.0,
                "label": "unknown",
                "generated_at": None,
                "normalized_score": 0.0,
            }
        score = float(summary.get("score", 0.0) or 0.0)
        return {
            "subject_id": subject_id,
            "score": score,
            "label": summary.get("label", "unknown"),
            "generated_at": summary.get("generated_at"),
            "normalized_score": round(score / 10, 2),
        }

    async def get_consent(self, subject_id: str) -> dict[str, Any] | None:
        return await self.client.get_consent(subject_id)

    @staticmethod
    def _normalize_input(payload: dict[str, Any]) -> tuple[int, int, int, str | None]:
        if {"mood_level", "stress_level", "energy_level"}.issubset(payload.keys()):
            return (
                max(1, min(5, int(payload["mood_level"]))),
                max(1, min(5, int(payload["stress_level"]))),
                max(1, min(5, int(payload["energy_level"]))),
                payload.get("note"),
            )

        score = max(1, min(10, int(payload.get("score", 5))))
        mood_level = max(1, min(5, round(((score - 1) / 9) * 4) + 1))
        emotion = str(payload.get("emotion", "")).strip().lower()
        note = payload.get("note")

        if emotion in {"lo âu", "căng thẳng", "buồn", "mệt mỏi", "stress", "sad"}:
            stress_level = min(5, max(3, 6 - mood_level + 1))
            energy_level = max(1, mood_level - 1)
        elif emotion in {"vui", "ổn", "bình tĩnh", "happy", "calm"}:
            stress_level = max(1, 5 - mood_level)
            energy_level = min(5, mood_level + 1)
        else:
            stress_level = max(1, min(5, 6 - mood_level))
            energy_level = mood_level

        return mood_level, stress_level, energy_level, note

    @staticmethod
    def _map_entry(item: dict[str, Any]) -> dict[str, Any]:
        mood_level = int(item.get("mood_level", 3) or 3)
        stress_level = int(item.get("stress_level", 3) or 3)
        score = max(1, min(10, round(((mood_level - 1) / 4) * 9) + 1))
        if mood_level >= 4 and stress_level <= 2:
            emotion = "ổn định"
        elif mood_level <= 2 and stress_level >= 4:
            emotion = "căng thẳng"
        else:
            emotion = "trung tính"
        return {
            "id": item.get("id"),
            "subject_id": item.get("pseudonym_id"),
            "score": score,
            "emotion": emotion,
            "note": item.get("note"),
            "created_at": item.get("created_at"),
            "raw": {
                "mood_level": mood_level,
                "stress_level": stress_level,
                "energy_level": item.get("energy_level"),
            },
        }


gateway_mood_service = GatewayMoodService()
