from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.core.exceptions import (
    AuthenticationError,
    ConflictError,
    NotFoundError,
    PolicyViolationError,
)
from app.core.security import hash_password, verify_password
from app.schemas.auth import ConsentOut, LoginRequest, RegisterRequest, UserOut


_USERS: dict[str, dict] = {}
_USERS_BY_EMAIL: dict[str, str] = {}
_CONSENTS: dict[str, dict] = {}
_ANON_SESSIONS: dict[str, dict] = {}


class AuthService:
    def register(self, payload: RegisterRequest) -> UserOut:
        email = payload.email.lower()
        if email in _USERS_BY_EMAIL:
            raise ConflictError("Email already registered")

        user_id = uuid4().hex
        record = {
            "id": user_id,
            "email": email,
            "full_name": payload.full_name,
            "role": payload.role,
            "password_hash": hash_password(payload.password),
            "is_active": True,
            "created_at": datetime.now(timezone.utc),
        }
        _USERS[user_id] = record
        _USERS_BY_EMAIL[email] = user_id
        return UserOut.model_validate(record)

    def authenticate(self, payload: LoginRequest) -> UserOut:
        email = payload.email.lower()
        user_id = _USERS_BY_EMAIL.get(email)
        if not user_id:
            raise AuthenticationError("Invalid credentials")

        user = _USERS[user_id]
        if not verify_password(payload.password, user["password_hash"]):
            raise AuthenticationError("Invalid credentials")

        return UserOut.model_validate(user)

    def get_user(self, user_id: str) -> UserOut:
        record = _USERS.get(user_id)
        if not record:
            raise NotFoundError("User not found")
        return UserOut.model_validate(record)

    def create_anonymous_session(self) -> dict:
        anon_session_id = uuid4().hex
        pseudonym_id = str(uuid4())
        record = {
            "anon_session_id": anon_session_id,
            "pseudonym_id": pseudonym_id,
            "created_at": datetime.now(timezone.utc),
        }
        _ANON_SESSIONS[anon_session_id] = record
        return record

    def validate_anonymous_session(self, anon_session_id: str) -> dict:
        record = _ANON_SESSIONS.get(anon_session_id)
        if not record:
            raise AuthenticationError("Invalid anonymous session")
        return record

    def record_consent(self, subject_id: str, accepted: bool, policy_version: str) -> ConsentOut:
        if not accepted:
            raise PolicyViolationError("Consent must be accepted to proceed")

        consent = {
            "subject_id": subject_id,
            "accepted": True,
            "policy_version": policy_version,
            "accepted_at": datetime.now(timezone.utc),
        }
        _CONSENTS[subject_id] = consent
        return ConsentOut.model_validate(consent)

    def has_consent(self, subject_id: str) -> bool:
        consent = _CONSENTS.get(subject_id)
        return bool(consent and consent.get("accepted"))

    def reset_state(self) -> None:
        _USERS.clear()
        _USERS_BY_EMAIL.clear()
        _CONSENTS.clear()
        _ANON_SESSIONS.clear()


auth_service = AuthService()