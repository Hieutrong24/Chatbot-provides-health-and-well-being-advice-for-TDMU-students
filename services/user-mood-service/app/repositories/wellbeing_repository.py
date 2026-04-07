from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.wellbeing_score import WellbeingScore


class WellbeingRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: dict, commit: bool = True) -> WellbeingScore:
        entity = WellbeingScore(**payload)
        self.db.add(entity)

        if commit:
            self.db.commit()
            self.db.refresh(entity)
        else:
            self.db.flush()

        return entity

    def get_latest(self, pseudonym_id: str) -> WellbeingScore | None:
        stmt = (
            select(WellbeingScore)
            .where(WellbeingScore.pseudonym_id == pseudonym_id)
            .order_by(desc(WellbeingScore.generated_at))
        )
        return self.db.scalar(stmt)