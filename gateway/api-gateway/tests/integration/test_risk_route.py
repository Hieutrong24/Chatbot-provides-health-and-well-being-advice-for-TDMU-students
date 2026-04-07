def test_risk_route(client):
    anon_response = client.post("/api/v1/auth/anonymous-session")
    anon_session_id = anon_response.headers["X-Anonymous-Session-Id"]

    response = client.post(
        "/api/v1/risk/analyze",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"text": "Gần đây mình thấy áp lực và hơi tuyệt vọng"},
    )
    assert response.status_code == 200
    assert response.json()["data"]["level"] in {"low", "medium", "high"}
