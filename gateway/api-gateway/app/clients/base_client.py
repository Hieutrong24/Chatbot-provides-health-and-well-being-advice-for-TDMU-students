from __future__ import annotations

from typing import Any, Awaitable, Callable

import httpx

from app.core.config import get_settings
from app.core.exceptions import DownstreamServiceError


class BaseClient:
    service_name = "base"

    def __init__(self, base_url: str = ""):
        self.settings = get_settings()
        self.base_url = base_url.rstrip("/")

    async def request_or_mock(
        self,
        *,
        method: str,
        path: str,
        mock_handler: Callable[[], Awaitable[Any]] | None = None,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        timeout: float | None = None,
        allow_404: bool = False,
    ) -> Any:
        if self.base_url:
            try:
                async with httpx.AsyncClient(
                    base_url=self.base_url,
                    timeout=timeout or self.settings.request_timeout_seconds,
                ) as client:
                    response = await client.request(method, path, json=json, params=params)
            except httpx.RequestError as exc:
                if mock_handler is not None and self.settings.enable_mock_clients:
                    return await mock_handler()
                raise DownstreamServiceError(f"{self.service_name} unavailable") from exc

            if allow_404 and response.status_code == 404:
                return None

            if response.is_error:
                if mock_handler is not None and self.settings.enable_mock_clients:
                    return await mock_handler()
                detail = self._extract_error_detail(response)
                raise DownstreamServiceError(f"{self.service_name} error: {detail}")

            if not response.content:
                return {}
            return response.json()

        if mock_handler is not None:
            return await mock_handler()

        raise DownstreamServiceError(f"{self.service_name} base url is not configured")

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
