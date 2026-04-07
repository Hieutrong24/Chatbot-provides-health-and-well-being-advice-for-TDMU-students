def test_mood_and_wellbeing_api_flow(client):
    consent_response = client.post(
        "/api/v1/consent",
        json={
            "pseudonym_id": "student001",
            "accepted": True,
            "scope": "chat,mood",
        },
    )
    assert consent_response.status_code == 200

    mood_response = client.post(
        "/api/v1/mood-logs",
        json={
            "pseudonym_id": "student001",
            "mood_level": 4,
            "stress_level": 2,
            "energy_level": 5,
            "note": "hom nay tot",
        },
    )
    assert mood_response.status_code == 200

    list_response = client.get("/api/v1/mood-logs/student001")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    wellbeing_response = client.get("/api/v1/wellbeing/student001")
    assert wellbeing_response.status_code == 200
    assert wellbeing_response.json()["pseudonym_id"] == "student001"