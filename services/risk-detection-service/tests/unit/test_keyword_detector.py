from app.services.keyword_detector import KeywordDetector


def test_keyword_detector_scores_positive_text():
    detector = KeywordDetector()
    assert detector.score("Toi dang muon tu tu") > 0
