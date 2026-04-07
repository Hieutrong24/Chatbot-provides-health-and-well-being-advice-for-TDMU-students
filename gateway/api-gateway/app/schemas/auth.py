from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=2, max_length=150)
    role: str = Field(default="user")
    locale: str = Field(default="vi-VN")
    channel: str = Field(default="app")
    send_verification_email: bool = Field(default=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    device_label: str | None = Field(default=None, max_length=100)


class RefreshTokenRequest(BaseModel):
    refresh_token: str
    device_label: str | None = Field(default=None, max_length=100)


class LogoutRequest(BaseModel):
    refresh_token: str | None = None
    session_id: UUID | None = None
    revoke_all: bool = False


class VerificationSendRequest(BaseModel):
    email: EmailStr | None = None


class VerificationConfirmRequest(BaseModel):
    token: str


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8, max_length=128)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


class ConsentRequest(BaseModel):
    accepted: bool = True
    policy_version: str = Field(default="2025.12")


class UserOut(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    role: str
    account_status: str = "active"
    is_email_verified: bool = False
    created_at: datetime
    anonymous_user_id: UUID | None = None


class TokenOut(BaseModel):
    access_token: str
    refresh_token: str | None = None
    token_type: str = "bearer"
    expires_in: int
    expires_at: datetime
    session_id: UUID | None = None
    user: UserOut


class SessionOut(BaseModel):
    id: UUID
    device_label: str | None = None
    issued_at: datetime
    expires_at: datetime
    revoked_at: datetime | None = None
    is_current: bool = False


class SessionListOut(BaseModel):
    items: list[SessionOut]


class AnonymousSessionOut(BaseModel):
    anon_session_id: str
    pseudonym_id: UUID
    created_at: datetime


class ConsentOut(BaseModel):
    subject_id: str
    accepted: bool
    policy_version: str
    accepted_at: datetime
    downstream: dict[str, Any] | None = None
