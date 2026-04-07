from __future__ import annotations

from fastapi import Request


def extract_bearer_token(request: Request) -> str | None:
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return None
    if not auth_header.lower().startswith("bearer "):
        return None
    return auth_header.split(" ", 1)[1].strip()


def collect_forward_headers(request: Request) -> dict[str, str]:
    allowed = {"x-request-id", "x-anonymous-session-id", "user-agent"}
    return {key: value for key, value in request.headers.items() if key.lower() in allowed}
