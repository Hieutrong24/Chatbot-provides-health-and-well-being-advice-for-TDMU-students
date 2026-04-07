from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.core.logger import get_logger

logger = get_logger(__name__)
_AUDIT_EVENTS: list[dict[str, Any]] = []


class AuditService:
    def log_event(self, event_type: str, payload: dict[str, Any]) -> None:
        record = {
            "event_type": event_type,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            **payload,
        }
        _AUDIT_EVENTS.append(record)
        logger.info(event_type, extra=record)

    def list_events(self) -> list[dict[str, Any]]:
        return list(_AUDIT_EVENTS)

    def reset_state(self) -> None:
        _AUDIT_EVENTS.clear()


audit_service = AuditService()
