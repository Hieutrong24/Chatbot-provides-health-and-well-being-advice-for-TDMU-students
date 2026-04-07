from app.ml.model_loader import load_model
from app.ml.preprocess import preprocess_text
from app.utils.risk_utils import clamp_score

_model = load_model()


def predict_risk_score(message: str) -> float:
    processed = preprocess_text(message)
    return clamp_score(_model.predict(processed))
