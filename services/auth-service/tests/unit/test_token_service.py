from app.adapters.jwt_adapter import create_access_token, decode_access_token


def test_access_token_roundtrip():
    token, _ = create_access_token({'id': '123', 'email': 'a@b.com', 'role': 'user'})
    payload = decode_access_token(token)
    assert payload['sub'] == '123'
