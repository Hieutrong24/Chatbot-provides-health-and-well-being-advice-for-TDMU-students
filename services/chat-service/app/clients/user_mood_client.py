from __future__ import annotations

from typing import Any

import httpx

from app.core.config import get_settings


class UserMoodClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    def check_consent(self, user_id: str | None) -> dict[str, Any]:
        if not user_id:
            return {"accepted": False}

        with httpx.Client(base_url=self.settings.user_mood_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            response = client.get(f"/api/v1/consent/{user_id}")
            if response.status_code == 404:
                return {"accepted": False}
            response.raise_for_status()
            payload = response.json()
        return {"accepted": bool(payload.get("accepted")), "scope": payload.get("scope")}

    def get_latest_state(self, user_id: str | None) -> dict[str, Any]:
        if not user_id:
            return {"summary": "Người dùng ẩn danh, không có hồ sơ wellbeing."}

        with httpx.Client(base_url=self.settings.user_mood_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            wellbeing_response = client.get(f"/api/v1/wellbeing/{user_id}")
            if wellbeing_response.status_code == 404:
                return {"summary": "Không có dữ liệu wellbeing gần nhất, ưu tiên phản hồi hỗ trợ chung."}
            wellbeing_response.raise_for_status()
            wellbeing = wellbeing_response.json()

            mood_response = client.get(f"/api/v1/mood-logs/{user_id}")
            mood_response.raise_for_status()
            mood_logs = mood_response.json()

        latest_note = None
        if isinstance(mood_logs, list) and mood_logs:
            latest_note = mood_logs[0].get("note")

        score = wellbeing.get("score")
        label = wellbeing.get("label")
        note_text = f" Ghi chú gần nhất: {latest_note}." if latest_note else ""
        return {
            "summary": f"Wellbeing gần nhất có điểm {score} và nhãn {label}.{note_text}",
            "score": score,
            "label": label,
            "latest_note": latest_note,
        }
