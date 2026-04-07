from __future__ import annotations

from fastapi import Depends, Request, Response

from app.core.config import Settings, get_settings
from app.policies.anon_session_policy import ensure_subject_context
from app.policies.auth_policy import require_authenticated_user
from app.policies.consent_policy import require_consent
from app.schemas.common import UserPrincipal


def get_app_settings() -> Settings:
    return get_settings()


def get_principal(
    request: Request,
    response: Response,
) -> UserPrincipal:
    return ensure_subject_context(request, response)


def get_consented_principal(
    request: Request,
    response: Response,
) -> UserPrincipal:
    return require_consent(request, response)


def get_auth_user(request: Request) -> UserPrincipal:
    return require_authenticated_user(request)
