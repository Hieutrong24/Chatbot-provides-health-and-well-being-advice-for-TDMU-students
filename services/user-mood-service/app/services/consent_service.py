from app.core.exceptions import AppException
from app.repositories.consent_repository import ConsentRepository
from app.utils.pseudonym import normalize_pseudonym_id


class ConsentService:
    def __init__(self, db):
        self.repo = ConsentRepository(db)

    def create(self, payload):
        if not payload.accepted:
            raise AppException('Consent must be accepted to proceed', 422)
        return self.repo.create(payload.model_dump())

    def get_latest(self, pseudonym_id: str):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        record = self.repo.get_latest(normalized_pseudonym_id)
        if record is None:
            raise AppException('Consent record not found', 404)
        return record
