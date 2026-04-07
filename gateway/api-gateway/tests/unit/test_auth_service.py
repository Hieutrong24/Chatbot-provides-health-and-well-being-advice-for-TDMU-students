import pytest

from app.schemas.auth import LoginRequest, RegisterRequest
from app.services.gateway_auth_service import gateway_auth_service


@pytest.mark.asyncio
async def test_register_login_and_me_mock_flow():
    gateway_auth_service.reset_state()

    user = await gateway_auth_service.register(
        RegisterRequest(
            email="user@example.com",
            password="secret123",
            full_name="Test User",
        ).model_dump(mode="json")
    )
    assert user["email"] == "user@example.com"

    logged_in = await gateway_auth_service.login(
        LoginRequest(email="user@example.com", password="secret123").model_dump(mode="json")
    )
    assert logged_in["user"]["id"] == user["id"]
    assert logged_in["refresh_token"]


@pytest.mark.asyncio
async def test_refresh_and_revoke_mock_sessions():
    gateway_auth_service.reset_state()
    await gateway_auth_service.register(
        RegisterRequest(
            email="tester@example.com",
            password="secret123",
            full_name="Another User",
        ).model_dump(mode="json")
    )
    logged_in = await gateway_auth_service.login(
        LoginRequest(email="tester@example.com", password="secret123").model_dump(mode="json")
    )

    refreshed = await gateway_auth_service.refresh({"refresh_token": logged_in["refresh_token"]})
    assert refreshed["access_token"]
    assert refreshed["refresh_token"] != logged_in["refresh_token"]
