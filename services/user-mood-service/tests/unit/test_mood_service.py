from app.db.session import SessionLocal
from app.schemas.consent import ConsentCreate
from app.schemas.mood import MoodCreate
from app.services.consent_service import ConsentService
from app.services.mood_service import MoodService
from app.services.wellbeing_service import WellbeingService


def test_create_mood_generates_wellbeing():
    db = SessionLocal()
    try:
        ConsentService(db).create(
            ConsentCreate(
                pseudonym_id="student001",
                accepted=True,
                scope="chat,mood",
            )
        )

        mood_service = MoodService(db)
        mood_service.create(
            MoodCreate(
                pseudonym_id="student001",
                mood_level=4,
                stress_level=2,
                energy_level=4,
                note="ok",
            )
        )

        score = WellbeingService(db).get_latest("student001")
        assert score.score >= 0
        assert score.label in {"good", "moderate", "low"}
    finally:
        db.close()