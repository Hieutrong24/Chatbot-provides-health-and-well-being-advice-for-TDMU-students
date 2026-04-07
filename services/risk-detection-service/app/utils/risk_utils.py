def clamp_score(value: float) -> float:
    return max(0.0, min(1.0, round(value, 4)))
