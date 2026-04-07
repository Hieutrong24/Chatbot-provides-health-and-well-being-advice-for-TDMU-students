from app.core.exceptions import AppException
from app.repositories.wellbeing_repository import WellbeingRepository
from app.utils.pseudonym import normalize_pseudonym_id


class WellbeingService:
    def __init__(self, db):
        self.repo = WellbeingRepository(db)

    def get_latest(self, pseudonym_id: str):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        score = self.repo.get_latest(normalized_pseudonym_id)
        if score is None:
            raise AppException('Wellbeing score not found', 404)
        return score
    


