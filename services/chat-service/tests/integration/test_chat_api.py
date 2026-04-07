from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_api():
    response = client.post("/api/v1/chat", json={"message": "Mình bị mất ngủ gần đây"})
    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert "answer" in data
