from __future__ import annotations

from typing import Any

from fastapi import Request

from app.clients.auth_service_client import AuthServiceClient
from app.core.config import get_settings
from app.core.exceptions import AuthenticationError
from app.utils.header_utils import collect_forward_headers, extract_bearer_token


class GatewayAuthService:
    def __init__(self):
        settings = get_settings()
        self.client = AuthServiceClient(settings.auth_service_base_url)

    async def register(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.register(payload, headers=self._forward_headers(request))

    async def login(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.login(payload, headers=self._forward_headers(request))

    async def me(self, request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.me(token, headers=self._forward_headers(request, include_authorization=False))

    async def refresh(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.refresh(payload, headers=self._forward_headers(request))

    async def logout(self, payload: dict[str, Any], request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.logout(token, payload, headers=self._forward_headers(request, include_authorization=False))

    async def send_verification(self, payload: dict[str, Any], request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.send_verification(token, payload, headers=self._forward_headers(request, include_authorization=False))

    async def confirm_verification(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.confirm_verification(payload, headers=self._forward_headers(request))

    async def forgot_password(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.forgot_password(payload, headers=self._forward_headers(request))

    async def reset_password(self, payload: dict[str, Any], request: Request | None = None) -> dict[str, Any]:
        return await self.client.reset_password(payload, headers=self._forward_headers(request))

    async def change_password(self, payload: dict[str, Any], request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.change_password(token, payload, headers=self._forward_headers(request, include_authorization=False))

    async def list_sessions(self, request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.list_sessions(token, headers=self._forward_headers(request, include_authorization=False))

    async def revoke_session(self, session_id: str, request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.revoke_session(token, session_id, headers=self._forward_headers(request, include_authorization=False))

    async def revoke_all_sessions(self, request: Request) -> dict[str, Any]:
        token = self._require_bearer(request)
        return await self.client.revoke_all_sessions(token, headers=self._forward_headers(request, include_authorization=False))

    def reset_state(self) -> None:
        self.client.reset_state()

    @staticmethod
    def _require_bearer(request: Request) -> str:
        token = extract_bearer_token(request)
        if token is None:
            raise AuthenticationError("Authentication required")
        return token

    @staticmethod
    def _forward_headers(request: Request | None, include_authorization: bool = False) -> dict[str, str] | None:
        if request is None:
            return None
        headers = collect_forward_headers(request)
        if include_authorization and request.headers.get("Authorization"):
            headers["Authorization"] = request.headers["Authorization"]
        return headers or None


gateway_auth_service = GatewayAuthService()
