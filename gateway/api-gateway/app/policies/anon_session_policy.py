from __future__ import annotations

from fastapi import Request, Response

from app.schemas.common import UserPrincipal
from app.services.auth_service import auth_service


def ensure_subject_context(request: Request, response: Response) -> UserPrincipal:
    user = getattr(request.state, "user", None)
    if user is not None:
        principal = UserPrincipal(
            id=user.id,
            email=user.email,
            role=user.role,
            is_anonymous=False,
            pseudonym_id=None,
            anon_session_id=None,
        )
        request.state.subject_id = f"user:{user.id}"
        request.state.principal = principal
        return principal

    anon_session_id = (
        request.headers.get("X-Anonymous-Session-Id")
        or request.cookies.get("anon_session_id")
        or getattr(request.state, "anon_session_id", None)
    )

    if anon_session_id:
        record = auth_service.validate_anonymous_session(anon_session_id)
    else:
        record = auth_service.create_anonymous_session()
        anon_session_id = record["anon_session_id"]
        request.state.new_anon_session_created = True

    pseudonym_id = record["pseudonym_id"]

    principal = UserPrincipal(
        id=f"anon:{pseudonym_id}",
        role="anonymous",
        is_anonymous=True,
        anon_session_id=anon_session_id,
        pseudonym_id=pseudonym_id,
    )

    request.state.anon_session_id = anon_session_id
    request.state.subject_id = principal.id
    request.state.principal = principal
    return principal