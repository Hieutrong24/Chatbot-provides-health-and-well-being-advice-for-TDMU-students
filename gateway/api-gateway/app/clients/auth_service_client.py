from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

import httpx

from app.core.config import get_settings
from app.core.exceptions import (
    AuthenticationError,
    ConflictError,
    DownstreamServiceError,
    GatewayException,
    NotFoundError,
    PolicyViolationError,
    RateLimitExceededError,
)
from app.core.security import create_access_token, decode_access_token


_MOCK_USERS: dict[str, dict[str, Any]] = {}
_MOCK_USERS_BY_EMAIL: dict[str, str] = {}
_MOCK_REFRESH_TOKENS: dict[str, dict[str, Any]] = {}


class AuthServiceClient:
    service_name = "auth-service"

    def __init__(self, base_url: str = ""):
        self.settings = get_settings()
        self.base_url = base_url.rstrip("/")

    async def register(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            email = str(payload["email"]).strip().lower()
            if email in _MOCK_USERS_BY_EMAIL:
                raise ConflictError("Email already registered")
            user_id = str(uuid4())
            anon_id = str(uuid4())
            now = datetime.now(timezone.utc).isoformat()
            user = {
                "id": user_id,
                "email": email,
                "full_name": payload["full_name"].strip(),
                "role": payload.get("role", "user"),
                "account_status": "active",
                "is_email_verified": False,
                "created_at": now,
                "anonymous_user_id": anon_id,
                "password": payload["password"],
            }
            _MOCK_USERS[user_id] = user
            _MOCK_USERS_BY_EMAIL[email] = user_id
            return {k: v for k, v in user.items() if k != "password"}

        return await self._request("POST", "/api/v1/auth/register", json=payload, headers=headers, mock_handler=mock)

    async def login(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            email = str(payload["email"]).strip().lower()
            user_id = _MOCK_USERS_BY_EMAIL.get(email)
            if user_id is None:
                raise AuthenticationError("Invalid credentials")
            user = _MOCK_USERS[user_id]
            if user.get("password") != payload["password"]:
                raise AuthenticationError("Invalid credentials")
            access_token, expires_at = create_access_token(user)
            refresh_token = str(uuid4())
            session_id = str(uuid4())
            _MOCK_REFRESH_TOKENS[refresh_token] = {
                "user_id": user_id,
                "session_id": session_id,
                "device_label": payload.get("device_label"),
                "expires_at": expires_at,
                "revoked": False,
            }
            return {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "token_type": "bearer",
                "expires_in": self.settings.access_token_expire_minutes * 60,
                "expires_at": expires_at.isoformat(),
                "session_id": session_id,
                "user": {k: v for k, v in user.items() if k != "password"},
            }

        return await self._request("POST", "/api/v1/auth/login", json=payload, headers=headers, mock_handler=mock)

    async def me(self, token: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            payload = decode_access_token(token)
            user = _MOCK_USERS.get(str(payload["sub"]))
            if user is None:
                raise AuthenticationError("Authenticated user not found")
            return {k: v for k, v in user.items() if k != "password"}

        return await self._request("GET", "/api/v1/auth/me", headers=auth_headers, mock_handler=mock)

    async def refresh(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            token_record = _MOCK_REFRESH_TOKENS.get(payload["refresh_token"])
            if token_record is None or token_record.get("revoked"):
                raise AuthenticationError("Invalid or expired refresh token")
            user = _MOCK_USERS.get(token_record["user_id"])
            if user is None:
                raise AuthenticationError("User not found for refresh token")
            token_record["revoked"] = True
            access_token, expires_at = create_access_token(user)
            refresh_token = str(uuid4())
            session_id = str(uuid4())
            _MOCK_REFRESH_TOKENS[refresh_token] = {
                "user_id": token_record["user_id"],
                "session_id": session_id,
                "device_label": payload.get("device_label") or token_record.get("device_label"),
                "expires_at": expires_at,
                "revoked": False,
            }
            return {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "token_type": "bearer",
                "expires_in": self.settings.access_token_expire_minutes * 60,
                "expires_at": expires_at.isoformat(),
                "session_id": session_id,
                "user": {k: v for k, v in user.items() if k != "password"},
            }

        return await self._request("POST", "/api/v1/auth/refresh", json=payload, headers=headers, mock_handler=mock)

    async def logout(self, token: str, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            if payload.get("revoke_all"):
                user_id = str(decode_access_token(token)["sub"])
                for record in _MOCK_REFRESH_TOKENS.values():
                    if record.get("user_id") == user_id:
                        record["revoked"] = True
            elif payload.get("refresh_token") and payload["refresh_token"] in _MOCK_REFRESH_TOKENS:
                _MOCK_REFRESH_TOKENS[payload["refresh_token"]]["revoked"] = True
            return {"message": "Logged out successfully", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/auth/logout", json=payload, headers=auth_headers, mock_handler=mock)

    async def send_verification(self, token: str, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            return {"message": "Verification email prepared", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/verification/send", json=payload, headers=auth_headers, mock_handler=mock)

    async def confirm_verification(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"message": "Email verified successfully", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/verification/confirm", json=payload, headers=headers, mock_handler=mock)

    async def forgot_password(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"message": "If the account exists, a reset email has been prepared", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/passwords/forgot", json=payload, headers=headers, mock_handler=mock)

    async def reset_password(self, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"message": "Password reset successfully", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/passwords/reset", json=payload, headers=headers, mock_handler=mock)

    async def change_password(self, token: str, payload: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            user_id = str(decode_access_token(token)["sub"])
            user = _MOCK_USERS.get(user_id)
            if user is None:
                raise AuthenticationError("User not found")
            if user.get("password") != payload["current_password"]:
                raise AuthenticationError("Current password is incorrect")
            user["password"] = payload["new_password"]
            return {"message": "Password changed successfully", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("POST", "/api/v1/passwords/change", json=payload, headers=auth_headers, mock_handler=mock)

    async def list_sessions(self, token: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            user_id = str(decode_access_token(token)["sub"])
            items = []
            for record in _MOCK_REFRESH_TOKENS.values():
                if record.get("user_id") == user_id and not record.get("revoked"):
                    items.append(
                        {
                            "id": record["session_id"],
                            "device_label": record.get("device_label"),
                            "issued_at": datetime.now(timezone.utc).isoformat(),
                            "expires_at": record["expires_at"].isoformat(),
                            "revoked_at": None,
                            "is_current": False,
                        }
                    )
            return {"items": items}

        return await self._request("GET", "/api/v1/sessions", headers=auth_headers, mock_handler=mock)

    async def revoke_session(self, token: str, session_id: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            for record in _MOCK_REFRESH_TOKENS.values():
                if record.get("session_id") == session_id:
                    record["revoked"] = True
            return {"message": "Session revoked", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("DELETE", f"/api/v1/sessions/{session_id}", headers=auth_headers, mock_handler=mock)

    async def revoke_all_sessions(self, token: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
        auth_headers = dict(headers or {})
        auth_headers["Authorization"] = f"Bearer {token}"

        async def mock() -> dict[str, Any]:
            user_id = str(decode_access_token(token)["sub"])
            for record in _MOCK_REFRESH_TOKENS.values():
                if record.get("user_id") == user_id:
                    record["revoked"] = True
            return {"message": "All sessions revoked", "timestamp": datetime.now(timezone.utc).isoformat()}

        return await self._request("DELETE", "/api/v1/sessions/revoke-all", headers=auth_headers, mock_handler=mock)

    async def _request(
        self,
        method: str,
        path: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        mock_handler=None,
    ) -> Any:
        timeout = self.settings.auth_service_timeout_seconds or self.settings.request_timeout_seconds
        if self.base_url:
            try:
                async with httpx.AsyncClient(base_url=self.base_url, timeout=timeout) as client:
                    response = await client.request(method, path, json=json, headers=headers)
            except httpx.RequestError as exc:
                if mock_handler is not None and self.settings.enable_mock_clients:
                    return await mock_handler()
                raise DownstreamServiceError(f"{self.service_name} unavailable") from exc
            if response.is_error:
                if mock_handler is not None and self.settings.enable_mock_clients:
                    return await mock_handler()
                self._raise_for_response(response)
            if not response.content:
                return {}
            return response.json()
        if mock_handler is not None:
            return await mock_handler()
        raise DownstreamServiceError(f"{self.service_name} base url is not configured")

    @staticmethod
    def _raise_for_response(response: httpx.Response) -> None:
        detail = AuthServiceClient._extract_error_detail(response)
        status_code = response.status_code
        if status_code == 401:
            raise AuthenticationError(detail)
        if status_code == 403:
            raise PolicyViolationError(detail)
        if status_code == 404:
            raise NotFoundError(detail)
        if status_code == 409:
            raise ConflictError(detail)
        if status_code == 429:
            raise RateLimitExceededError(detail)
        if status_code == 422:
            raise GatewayException(detail, status_code=422, code="validation_error")
        raise DownstreamServiceError(f"{AuthServiceClient.service_name} error: {detail}")

    @staticmethod
    def _extract_error_detail(response: httpx.Response) -> str:
        try:
            payload = response.json()
        except ValueError:
            payload = None
        if isinstance(payload, dict):
            detail = payload.get("detail")
            if isinstance(detail, str) and detail.strip():
                return detail
            message = payload.get("message")
            if isinstance(message, str) and message.strip():
                return message
        return f"HTTP {response.status_code}"

    def reset_state(self) -> None:
        _MOCK_USERS.clear()
        _MOCK_USERS_BY_EMAIL.clear()
        _MOCK_REFRESH_TOKENS.clear()
