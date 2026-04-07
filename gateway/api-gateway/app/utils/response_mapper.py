from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


def build_payload(
    *,
    success: bool,
    message: str,
    data: Any = None,
    request_id: str | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    base_meta = {
        "request_id": request_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    if meta:
        base_meta.update(meta)
    return {
        "success": success,
        "message": message,
        "data": data,
        "meta": base_meta,
    }


def success_response(
    *,
    data: Any = None,
    message: str = "OK",
    status_code: int = 200,
    request_id: str | None = None,
    meta: dict[str, Any] | None = None,
) -> JSONResponse:
    payload = build_payload(
        success=True,
        message=message,
        data=data,
        request_id=request_id,
        meta=meta,
    )
    return JSONResponse(status_code=status_code, content=jsonable_encoder(payload))


def error_response(
    *,
    message: str,
    status_code: int,
    request_id: str | None = None,
    code: str = "error",
    details: Any = None,
) -> JSONResponse:
    meta = {"code": code}
    if details is not None:
        meta["details"] = details
    payload = build_payload(
        success=False,
        message=message,
        data=None,
        request_id=request_id,
        meta=meta,
    )
    return JSONResponse(status_code=status_code, content=jsonable_encoder(payload))
