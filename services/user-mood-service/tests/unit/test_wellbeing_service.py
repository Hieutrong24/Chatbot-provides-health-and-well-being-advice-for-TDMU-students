from app.core.exceptions import AppException
from app.db.session import SessionLocal
from app.services.wellbeing_service import WellbeingService


def test_get_missing_wellbeing_raises():
    db = SessionLocal()
    try:
        service = WellbeingService(db)
        try:
            service.get_latest('unknown')
            assert False
        except AppException as exc:
            assert exc.status_code == 404
    finally:
        db.close()
