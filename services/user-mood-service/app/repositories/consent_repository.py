from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.consent_record import ConsentRecord


class ConsentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: dict) -> ConsentRecord:
        normalized = {
            "pseudonym_id": payload["pseudonym_id"],
            "consent_version": payload.get("consent_version", "1.0"),
            "accepted": payload.get("accepted", False),
            "consent_type": "privacy",
        }
        entity = ConsentRecord(**normalized)
        entity.scope = payload.get("scope", "privacy")
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def get_latest(self, pseudonym_id) -> ConsentRecord | None:
        stmt = (
            select(ConsentRecord)
            .where(ConsentRecord.pseudonym_id == pseudonym_id)
            .order_by(desc(ConsentRecord.granted_at))
        )
        return self.db.scalar(stmt)