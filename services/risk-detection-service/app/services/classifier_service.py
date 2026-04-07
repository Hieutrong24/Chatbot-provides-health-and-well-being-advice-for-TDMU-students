from app.ml.inference import predict_risk_score


class ClassifierService:
    def score(self, message: str) -> float:
        return predict_risk_score(message)
