import os

import pytest
from httpx import ASGITransport, AsyncClient

os.environ.setdefault('DATABASE_URL', 'sqlite+aiosqlite:///:memory:')

from app.main import app


@pytest.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url='http://testserver') as ac:
        yield ac
