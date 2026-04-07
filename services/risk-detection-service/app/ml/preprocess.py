from app.utils.text_normalizer import normalize_text


def preprocess_text(text: str) -> str:
    return normalize_text(text)
