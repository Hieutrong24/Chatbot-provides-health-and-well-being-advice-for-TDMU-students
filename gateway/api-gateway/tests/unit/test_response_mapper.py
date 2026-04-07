from app.utils.response_mapper import build_payload


def test_build_payload():
    payload = build_payload(success=True, message="ok", data={"x": 1}, request_id="abc123")
    assert payload["success"] is True
    assert payload["message"] == "ok"
    assert payload["data"]["x"] == 1
    assert payload["meta"]["request_id"] == "abc123"
