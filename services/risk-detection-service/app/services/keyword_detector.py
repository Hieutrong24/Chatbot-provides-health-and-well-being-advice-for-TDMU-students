from pathlib import Path

import yaml

from app.ml.preprocess import preprocess_text
from app.utils.risk_utils import clamp_score

_RULE_FILES_WITH_WEIGHTS = {
    "suicide_keywords.yaml": 0.95,
    "self_harm_patterns.yaml": 0.90,
    "violence_patterns.yaml": 0.80,
}
_RULE_DIR = Path(__file__).resolve().parent.parent / "rules"


class KeywordDetector:
    def __init__(self) -> None:
        self.keyword_weights: dict[str, float] = {}
        for file_name, weight in _RULE_FILES_WITH_WEIGHTS.items():
            data = yaml.safe_load((_RULE_DIR / file_name).read_text(encoding="utf-8")) or {}
            for keyword in data.get("keywords", []):
                normalized_keyword = preprocess_text(keyword)
                self.keyword_weights[normalized_keyword] = max(
                    weight,
                    self.keyword_weights.get(normalized_keyword, 0.0),
                )

    def score(self, message: str) -> float:
        text = preprocess_text(message)
        hit_weights = [weight for keyword, weight in self.keyword_weights.items() if keyword in text]
        if not hit_weights:
            return 0.0
        bonus = 0.05 * max(len(hit_weights) - 1, 0)
        return clamp_score(min(max(hit_weights) + bonus, 1.0))
