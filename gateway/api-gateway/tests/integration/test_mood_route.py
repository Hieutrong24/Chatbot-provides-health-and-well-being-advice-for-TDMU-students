def test_mood_and_wellbeing_routes(client):
    anon_response = client.post("/api/v1/auth/anonymous-session")
    anon_session_id = anon_response.headers["X-Anonymous-Session-Id"]

    client.post(
        "/api/v1/auth/consent",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"accepted": True, "policy_version": "2025.12"},
    )

    create_response = client.post(
        "/api/v1/mood/entries",
        headers={"X-Anonymous-Session-Id": anon_session_id},
        json={"score": 7, "emotion": "calm", "note": "Hôm nay khá ổn"},
    )
    assert create_response.status_code == 201

    list_response = client.get("/api/v1/mood/entries", headers={"X-Anonymous-Session-Id": anon_session_id})
    assert list_response.status_code == 200
    assert list_response.json()["data"]["total"] == 1

    wellbeing_response = client.get("/api/v1/wellbeing/insights", headers={"X-Anonymous-Session-Id": anon_session_id})
    assert wellbeing_response.status_code == 200
    assert wellbeing_response.json()["data"]["average_mood_score"] == 7.0
