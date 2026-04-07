from statistics import mean

from app.core.exceptions import AppException
from app.repositories.consent_repository import ConsentRepository
from app.repositories.mood_repository import MoodRepository
from app.repositories.wellbeing_repository import WellbeingRepository
from app.utils.pseudonym import normalize_pseudonym_id


class MoodService:
    def __init__(self, db):
        self.db = db
        self.repo = MoodRepository(db)
        self.wellbeing_repo = WellbeingRepository(db)
        self.consent_repo = ConsentRepository(db)

    def create(self, payload):
        try:
            normalized_pseudonym_id = normalize_pseudonym_id(payload.pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        consent = self.consent_repo.get_latest(normalized_pseudonym_id)
        if consent is None or not consent.accepted:
            raise AppException('Consent is required before storing mood data', 422)

        try:
            entry = self.repo.create(
                {
                    **payload.model_dump(),
                    'pseudonym_id': normalized_pseudonym_id,
                },
                commit=False,
            )
            self._update_wellbeing(normalized_pseudonym_id, commit=False)
            self.db.commit()
            self.db.refresh(entry)
            return entry
        except Exception:
            self.db.rollback()
            raise

    def list_by_pseudonym(self, pseudonym_id: str | None):
        if not pseudonym_id:
            raise AppException('pseudonym_id is required', 422)

        try:
            normalized_pseudonym_id = normalize_pseudonym_id(pseudonym_id)
        except ValueError as exc:
            raise AppException('Invalid pseudonym_id', 422) from exc

        return self.repo.list_by_pseudonym(normalized_pseudonym_id)

    def _update_wellbeing(self, pseudonym_id: str, commit: bool = True):
        entries = self.repo.list_by_pseudonym(pseudonym_id)[:7]
        if not entries:
            return None

        mood_avg = mean([e.mood_level for e in entries])
        stress_avg = mean([e.stress_level for e in entries])
        energy_avg = mean([e.energy_level for e in entries])

        score = round(((mood_avg + energy_avg) / 2 * 20) - (stress_avg * 5), 2)
        score = max(0.0, min(100.0, score))
        label = 'good' if score >= 70 else 'moderate' if score >= 40 else 'low'

        return self.wellbeing_repo.create(
            {
                'pseudonym_id': pseudonym_id,
                'score': score,
                'label': label,
            },
            commit=commit,
        )
