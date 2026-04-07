import hashlib


def generate_pseudonym(seed: str) -> str:
    return hashlib.sha256(seed.encode('utf-8')).hexdigest()[:16]
