from sqlalchemy.exc import IntegrityError

from app.core.exceptions import ConflictException, NotFoundException
from app.repositories.collection_repository import CollectionRepository


class CollectionService:
    def __init__(self, repository: CollectionRepository):
        self.repository = repository

    def create_collection(self, name: str, slug: str, description: str | None = None):
        if self.repository.get_by_slug(slug):
            raise ConflictException('Collection slug already exists', code='collection_slug_exists')
        if self.repository.get_by_name(name):
            raise ConflictException('Collection name already exists', code='collection_name_exists')
        try:
            entity = self.repository.create(name=name, slug=slug, description=description)
            self.repository.db.commit()
            self.repository.db.refresh(entity)
            return entity
        except IntegrityError as exc:
            self.repository.db.rollback()
            raise ConflictException('Collection already exists', code='collection_conflict') from exc

    def list_collections(self):
        return self.repository.list()

    def get_by_slug(self, slug: str):
        entity = self.repository.get_by_slug(slug)
        if entity is None:
            raise NotFoundException('Collection not found', code='collection_not_found')
        return entity
