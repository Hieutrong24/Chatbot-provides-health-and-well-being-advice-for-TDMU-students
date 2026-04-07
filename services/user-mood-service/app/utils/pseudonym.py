from uuid import UUID


ANON_PREFIX = 'anon:'


def normalize_pseudonym_id(value: str | UUID) -> str:
    if isinstance(value, UUID):
        return str(value)

    raw = str(value).strip()
    if raw.startswith(ANON_PREFIX):
        raw = raw[len(ANON_PREFIX):]
    return str(UUID(raw))
