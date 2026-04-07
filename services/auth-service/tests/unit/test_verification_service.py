from app.utils.email_template_builder import build_verification_email


def test_build_verification_email_contains_token():
    url, text_body, _ = build_verification_email('Hi', 'abc123')
    assert 'abc123' in url
    assert 'abc123' in text_body
