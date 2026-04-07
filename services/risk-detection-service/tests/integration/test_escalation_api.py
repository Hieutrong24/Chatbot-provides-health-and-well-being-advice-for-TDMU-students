def test_escalation_api(client):
    screening = client.post(
        "/api/v1/screening",
        json={"session_id": "s2", "message": "Toi muon tu tu ngay hom nay"},
    )
    incident_id = screening.json()["incident_id"]

    response = client.post(
        "/api/v1/escalation",
        json={"incident_id": incident_id, "channel": "hotline", "note": "Can can thiep"},
    )
    assert response.status_code == 200
    assert response.json()["action"] == "escalated"


def test_escalation_returns_404_when_incident_missing(client):
    response = client.post(
        "/api/v1/escalation",
        json={"incident_id": 9999, "channel": "hotline", "note": "Can can thiep"},
    )
    assert response.status_code == 404


def test_escalation_rejects_invalid_channel(client):
    screening = client.post(
        "/api/v1/screening",
        json={"session_id": "s3", "message": "Toi muon tu tu va rat vo vong"},
    )
    incident_id = screening.json()["incident_id"]

    response = client.post(
        "/api/v1/escalation",
        json={"incident_id": incident_id, "channel": "sms", "note": "Thu kenh sai"},
    )
    assert response.status_code == 400


def test_escalation_rejects_medium_incident(client):
    screening = client.post(
        "/api/v1/screening",
        json={"session_id": "s4", "message": "Toi cam thay rat ap luc va vo vong"},
    )
    incident_id = screening.json()["incident_id"]

    response = client.post(
        "/api/v1/escalation",
        json={"incident_id": incident_id, "channel": "hotline", "note": "Thu escalate medium"},
    )
    assert response.status_code == 400
