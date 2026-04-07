from app.services.response_postprocessor import ResponsePostprocessor


def test_response_postprocessor_high_risk_actions():
    service = ResponsePostprocessor()
    actions = service.actions_from_risk("high")
    assert len(actions) >= 1
