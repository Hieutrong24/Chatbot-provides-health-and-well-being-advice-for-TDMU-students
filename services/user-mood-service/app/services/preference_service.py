from app.core.exceptions import AppException
from app.repositories.consent_repository import ConsentRepository
from app.repositories.preference_repository import PreferenceRepository
from app.utils.pseudonym import normalize_pseudonym_id


class PreferenceService:
    def __init__(self, db):
        self.repo = PreferenceRepository(db)
        self.consent_repo = ConsentRepository(db)

    def upsert(self, payload):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(payload.pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        consent = self.consent_repo.get_latest(normalized_pseudonym_id)
        if consent is None or not consent.accepted:
            raise AppException('Consent is required before storing preferences', 422)
        return self.repo.upsert({**payload.model_dump(), 'pseudonym_id': normalized_pseudonym_id})

    def get(self, pseudonym_id: str):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        pref = self.repo.get_by_pseudonym(normalized_pseudonym_id)
        if pref is None:
            raise AppException('Preference not found', 404)
        return pref
