from app.core.security import sha256_text


def hash_request_ip(request) -> str | None:
    if request is None or request.client is None:
        return None
    return sha256_text(request.client.host)


def hash_user_agent(request) -> str | None:
    if request is None:
        return None
    user_agent = request.headers.get('user-agent')
    if not user_agent:
        return None
    return sha256_text(user_agent)
