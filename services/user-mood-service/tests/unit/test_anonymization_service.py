from app.db.session import SessionLocal
from app.services.anonymization_service import AnonymizationService


def test_anonymize_payload_masks_sensitive_data():
    db = SessionLocal()
    try:
        service = AnonymizationService(db)
        row = service.anonymize_payload('session-1', 'Tên tôi là Nguyen Van A, email abc@example.com, số 0912345678')
        assert '[EMAIL]' in row.masked_payload
        assert '[PHONE]' in row.masked_payload
        assert row.pseudonym_id
    finally:
        db.close()
