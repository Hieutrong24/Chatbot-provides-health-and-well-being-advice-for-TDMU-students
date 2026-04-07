def test_chat_route_requires_consent_then_succeeds(client):
    anon_response = client.post("/api/v1/auth/anonymous-session")
    assert anon_response.status_code == 200
    anon_session_id = anon_response.headers["X-Anonymous-Session-Id"]

    blocked = client.post(
        "/api/v1/chat/messages",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"message": "Mình đang rất căng thẳng vì kỳ thi"},
    )
    assert blocked.status_code == 403

    consent = client.post(
        "/api/v1/auth/consent",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"accepted": True, "policy_version": "2025.12"},
    )
    assert consent.status_code == 200

    response = client.post(
        "/api/v1/chat/messages",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"message": "Mình đang rất căng thẳng vì kỳ thi"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["data"]["session_id"]
    assert body["data"]["risk"]["level"] in {"low", "medium", "high"}
