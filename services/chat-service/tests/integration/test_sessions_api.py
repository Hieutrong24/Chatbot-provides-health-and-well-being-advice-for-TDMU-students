from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_and_get_session():
    created = client.post("/api/v1/sessions", json={"title": "Phiên mới", "is_anonymous": True})
    assert created.status_code == 200
    session_id = created.json()["id"]
    fetched = client.get(f"/api/v1/sessions/{session_id}")
    assert fetched.status_code == 200
