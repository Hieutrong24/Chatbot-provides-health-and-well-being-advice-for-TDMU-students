from app.services.classifier_service import ClassifierService


def test_classifier_service_returns_score():
    score = ClassifierService().score("Toi thay vo vong va khong muon song")
    assert 0 <= score <= 1
