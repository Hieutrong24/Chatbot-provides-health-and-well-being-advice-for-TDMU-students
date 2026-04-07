import pytest

from app.policies.password_policy import validate_password_strength


@pytest.mark.parametrize('password', ['weakpass', 'WEAKPASS1', 'weakpass1'])
def test_password_policy_rejects_weak(password):
    with pytest.raises(Exception):
        validate_password_strength(password)
