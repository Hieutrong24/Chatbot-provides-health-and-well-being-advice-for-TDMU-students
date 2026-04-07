from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.mood_entry import MoodEntry


class MoodRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: dict, commit: bool = True) -> MoodEntry:
        entity = MoodEntry(**payload)
        self.db.add(entity)

        if commit:
            self.db.commit()
            self.db.refresh(entity)
        else:
            self.db.flush()

        return entity

    def list_by_pseudonym(self, pseudonym_id: str) -> list[MoodEntry]:
        stmt = (
            select(MoodEntry)
            .where(MoodEntry.pseudonym_id == pseudonym_id)
            .order_by(desc(MoodEntry.created_at))
        )
        return list(self.db.scalars(stmt).all())