from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user_profile import UserProfile


class ProfileRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: dict) -> UserProfile:
        entity = UserProfile(**payload)
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def get_by_pseudonym(self, pseudonym_id: str) -> UserProfile | None:
        return self.db.scalar(select(UserProfile).where(UserProfile.pseudonym_id == pseudonym_id))

    def update(self, entity: UserProfile, updates: dict) -> UserProfile:
        for key, value in updates.items():
            setattr(entity, key, value)
        self.db.commit()
        self.db.refresh(entity)
        return entity
