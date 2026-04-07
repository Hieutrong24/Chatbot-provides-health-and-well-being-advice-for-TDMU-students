from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=2, max_length=150)
    role: str = Field(default='user')
    locale: str = Field(default='vi-VN')
    channel: str = Field(default='app')
    send_verification_email: bool = Field(default=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    device_label: str | None = Field(default=None, max_length=100)


class LogoutRequest(BaseModel):
    refresh_token: str | None = None
    session_id: UUID | None = None
    revoke_all: bool = False


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    email: EmailStr
    full_name: str
    role: str
    account_status: str
    is_email_verified: bool
    created_at: datetime


class AuthenticatedUserOut(UserOut):
    anonymous_user_id: UUID | None = None
