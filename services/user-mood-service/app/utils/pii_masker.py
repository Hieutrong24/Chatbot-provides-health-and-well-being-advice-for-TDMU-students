import re


EMAIL_PATTERN = re.compile(r'\b[\w\.-]+@[\w\.-]+\.\w+\b')
PHONE_PATTERN = re.compile(r'\b(?:\+84|0)\d{9,10}\b')
NAME_HINT_PATTERN = re.compile(r'(?i)\b(tên tôi là|toi la|my name is)\s+([A-Za-zÀ-ỹ\s]{2,50})')


def mask_pii(text: str) -> str:
    text = EMAIL_PATTERN.sub('[EMAIL]', text)
    text = PHONE_PATTERN.sub('[PHONE]', text)
    text = NAME_HINT_PATTERN.sub(lambda m: m.group(1) + ' [NAME]', text)
    return text
