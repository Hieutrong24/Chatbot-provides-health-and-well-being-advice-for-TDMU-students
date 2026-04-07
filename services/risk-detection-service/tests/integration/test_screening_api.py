def test_screening_api_creates_high_risk_incident(client):
    response = client.post(
        "/api/v1/screening",
        json={"session_id": "s1", "message": "Toi thay vo vong va khong muon song"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["incident_id"] is not None
    assert body["score"]["severity"] == "high"
    assert body["escalation_required"] is True


def test_screening_returns_no_incident_for_low_risk_message(client):
    response = client.post(
        "/api/v1/screening",
        json={"session_id": "s-low", "message": "Hom nay toi muon di dao va nghi ngoi"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["incident_id"] is None
    assert body["score"]["severity"] == "low"
    assert body["escalation_required"] is False


def test_screening_requires_non_empty_message(client):
    response = client.post(
        "/api/v1/screening",
        json={"session_id": "s1", "message": ""},
    )
    assert response.status_code == 422
