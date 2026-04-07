from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.preference import Preference


class PreferenceRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_pseudonym(self, pseudonym_id: str) -> Preference | None:
        return self.db.scalar(select(Preference).where(Preference.pseudonym_id == pseudonym_id))

    def upsert(self, payload: dict) -> Preference:
        entity = self.get_by_pseudonym(payload['pseudonym_id'])
        if entity is None:
            entity = Preference(**payload)
            self.db.add(entity)
        else:
            for key, value in payload.items():
                setattr(entity, key, value)
        self.db.commit()
        self.db.refresh(entity)
        return entity
