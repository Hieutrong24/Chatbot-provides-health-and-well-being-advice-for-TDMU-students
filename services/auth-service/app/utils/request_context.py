from dataclasses import dataclass


@dataclass
class RequestContext:
    request_id: str | None = None
    ip_hash: str | None = None
    user_agent_hash: str | None = None
