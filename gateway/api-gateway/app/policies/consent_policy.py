from __future__ import annotations

from fastapi import Request, Response

from app.core.exceptions import PolicyViolationError
from app.policies.anon_session_policy import ensure_subject_context
from app.schemas.common import UserPrincipal
from app.services.auth_service import auth_service


def require_consent(request: Request, response: Response) -> UserPrincipal:
    principal = ensure_subject_context(request, response)
    subject_id = principal.id
    if not auth_service.has_consent(subject_id):
        raise PolicyViolationError("Consent required before using this feature")
    return principal
