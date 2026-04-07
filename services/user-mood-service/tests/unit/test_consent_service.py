from app.core.exceptions import AppException
from app.db.session import SessionLocal
from app.services.consent_service import ConsentService
from app.schemas.consent import ConsentCreate


def test_create_consent_success():
    db = SessionLocal()
    try:
        service = ConsentService(db)
        payload = ConsentCreate(pseudonym_id='student001', accepted=True, scope='chat,mood')
        record = service.create(payload)
        assert record.id is not None
        assert record.accepted is True
    finally:
        db.close()


def test_create_consent_requires_acceptance():
    db = SessionLocal()
    try:
        service = ConsentService(db)
        payload = ConsentCreate(pseudonym_id='student001', accepted=False, scope='chat,mood')
        try:
            service.create(payload)
            assert False
        except AppException as exc:
            assert exc.status_code == 422
    finally:
        db.close()
