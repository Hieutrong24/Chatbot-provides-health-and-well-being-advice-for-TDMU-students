class RiskModel:
    def __init__(self) -> None:
        self.marker_weights = {
            "tu tu": 0.95,
            "khong muon song": 0.90,
            "muon chet": 0.90,
            "ket thuc cuoc doi": 0.95,
            "tu hai": 0.85,
            "chet": 0.80,
            "lam hai ban than": 0.85,
            "vo vong": 0.65,
            "tuyet vong": 0.70,
            "ap luc": 0.60,
        }

    def predict(self, text: str) -> float:
        matched_scores = [weight for marker, weight in self.marker_weights.items() if marker in text]
        if not matched_scores:
            return 0.10
        score = max(matched_scores)
        if len(matched_scores) > 1:
            score += 0.05 * (len(matched_scores) - 1)
        return min(score, 1.0)


def load_model() -> RiskModel:
    return RiskModel()
