from app.core.security import hash_password, verify_password


def test_password_hash_and_verify():
    stored = hash_password('StrongPass1')
    assert verify_password('StrongPass1', stored) is True
