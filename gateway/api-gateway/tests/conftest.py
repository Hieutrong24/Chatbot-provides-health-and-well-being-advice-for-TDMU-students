from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.config import get_settings
from app.services.auth_service import auth_service
from app.services.audit_service import audit_service
from app.services.gateway_auth_service import gateway_auth_service
from app.services.gateway_chat_service import gateway_chat_service
from app.services.gateway_mood_service import gateway_mood_service
from app.api.v1.endpoints.files import _FILE_INDEX


@pytest.fixture(autouse=True)
def reset_state():
    auth_service.reset_state()
    gateway_auth_service.reset_state()
    audit_service.reset_state()
    gateway_chat_service.reset_state()
    gateway_mood_service.client.reset_state()
    _FILE_INDEX.clear()
    settings = get_settings()
    settings.enable_mock_clients = True
    settings.enable_redis_rate_limit = False
    settings.rate_limit_per_minute = 1000
    storage = Path(settings.file_storage_path)
    if storage.exists():
        shutil.rmtree(storage)
    storage.mkdir(parents=True, exist_ok=True)
    yield
    if storage.exists():
        shutil.rmtree(storage)


@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client
