from app.core.exceptions import AppException
from app.repositories.consent_repository import ConsentRepository
from app.repositories.profile_repository import ProfileRepository
from app.utils.pseudonym import normalize_pseudonym_id


class ProfileService:
    def __init__(self, db):
        self.repo = ProfileRepository(db)
        self.consent_repo = ConsentRepository(db)

    def create(self, payload):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(payload.pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        consent = self.consent_repo.get_latest(normalized_pseudonym_id)
        if consent is None or not consent.accepted:
            raise AppException('Consent is required before storing profile data', 422)

        if self.repo.get_by_pseudonym(normalized_pseudonym_id):
            raise AppException('Profile already exists', 409)
        return self.repo.create({**payload.model_dump(), 'pseudonym_id': normalized_pseudonym_id})

    def get(self, pseudonym_id: str):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        profile = self.repo.get_by_pseudonym(normalized_pseudonym_id)
        if profile is None:
            raise AppException('Profile not found', 404)
        return profile

    def update(self, pseudonym_id: str, payload):
        profile = self.get(pseudonym_id)
        updates = payload.model_dump(exclude_none=True)
        if not updates:
            return profile
        return self.repo.update(profile, updates)
