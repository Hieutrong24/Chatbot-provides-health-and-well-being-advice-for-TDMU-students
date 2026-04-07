from __future__ import annotations

import mimetypes
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Request, Response, UploadFile
from fastapi.responses import FileResponse

from app.api.deps import get_principal, get_app_settings
from app.core.config import Settings
from app.core.exceptions import FileStorageError, NotFoundError
from app.schemas.common import UserPrincipal
from app.utils.response_mapper import success_response

router = APIRouter()

_FILE_INDEX: dict[str, dict] = {}


@router.post("/upload", summary="Upload a file")
async def upload_file(
    request: Request,
    file: UploadFile = File(...),
    principal: UserPrincipal = Depends(get_principal),
    settings: Settings = Depends(get_app_settings),
):
    storage_dir = Path(settings.file_storage_path)
    storage_dir.mkdir(parents=True, exist_ok=True)
    file_id = uuid4().hex
    suffix = Path(file.filename or "").suffix
    stored_name = f"{file_id}{suffix}"
    destination = storage_dir / stored_name
    try:
        content = await file.read()
        destination.write_bytes(content)
    except Exception as exc:
        raise FileStorageError("Unable to store uploaded file") from exc

    metadata = {
        "id": file_id,
        "original_name": file.filename,
        "stored_name": stored_name,
        "content_type": file.content_type,
        "size": len(content),
        "owner": principal.id,
    }
    _FILE_INDEX[file_id] = metadata
    return success_response(data=metadata, message="File uploaded", status_code=201, request_id=request.state.request_id)


@router.get("/{file_id}", summary="Download a file")
async def download_file(
    file_id: str,
    request: Request,
    principal: UserPrincipal = Depends(get_principal),
    settings: Settings = Depends(get_app_settings),
):
    metadata = _FILE_INDEX.get(file_id)
    if not metadata or metadata["owner"] != principal.id:
        raise NotFoundError("File not found")
    path = Path(settings.file_storage_path) / metadata["stored_name"]
    if not path.exists():
        raise NotFoundError("File not found")
    media_type, _ = mimetypes.guess_type(path.name)
    return FileResponse(path=path, filename=metadata["original_name"], media_type=media_type or "application/octet-stream")
