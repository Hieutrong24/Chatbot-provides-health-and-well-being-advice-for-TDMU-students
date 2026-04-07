from app.services.risk_engine import RiskEngine


def test_risk_engine_evaluate():
    result = RiskEngine().evaluate("Toi khong muon song nua")
    assert result.final_score >= 0
    assert result.severity in {"low", "medium", "high"}
