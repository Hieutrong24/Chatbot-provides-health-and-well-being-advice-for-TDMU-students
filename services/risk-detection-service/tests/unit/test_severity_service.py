from app.services.severity_service import SeverityService


def test_severity_levels():
    service = SeverityService()
    assert service.level(0.9) == "high"
    assert service.level(0.65) == "medium"
    assert service.level(0.2) == "low"
