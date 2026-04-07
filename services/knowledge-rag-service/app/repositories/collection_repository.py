from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.collection import Collection


class CollectionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, *, name: str, slug: str, description: str | None = None) -> Collection:
        entity = Collection(name=name, slug=slug, description=description)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def list(self) -> list[Collection]:
        return list(self.db.scalars(select(Collection).order_by(Collection.created_at.desc())).all())

    def get_by_id(self, collection_id: str) -> Collection | None:
        return self.db.get(Collection, collection_id)

    def get_by_name(self, name: str) -> Collection | None:
        return self.db.scalar(select(Collection).where(Collection.name == name))

    def get_by_slug(self, slug: str) -> Collection | None:
        return self.db.scalar(select(Collection).where(Collection.slug == slug))

    def delete(self, entity: Collection) -> None:
        self.db.delete(entity)
        self.db.flush()
