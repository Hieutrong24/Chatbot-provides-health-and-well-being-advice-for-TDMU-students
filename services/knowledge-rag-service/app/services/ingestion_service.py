from sqlalchemy.exc import IntegrityError

from app.core.exceptions import ConflictException, NotFoundException
from app.repositories.collection_repository import CollectionRepository
from app.repositories.document_repository import DocumentRepository
from app.services.parser_service import ParserService
from app.utils.hash_utils import sha256_text


class IngestionService:
    def __init__(
        self,
        document_repository: DocumentRepository,
        collection_repository: CollectionRepository,
        parser_service: ParserService,
    ):
        self.document_repository = document_repository
        self.collection_repository = collection_repository
        self.parser_service = parser_service

    def add_document(
        self,
        *,
        collection_id: str,
        title: str,
        content: str,
        mime_type: str,
        source_kind: str,
        source_uri: str | None,
    ):
        collection = self.collection_repository.get_by_id(collection_id)
        if collection is None:
            raise NotFoundException('Collection not found', code='collection_not_found')
        parsed_content = self.parser_service.parse_text(content)
        checksum = sha256_text(parsed_content)
        existing = self.document_repository.get_by_checksum_in_collection(collection_id, checksum)
        if existing is not None:
            raise ConflictException('Document already exists in collection', code='document_duplicate')
        db = self.document_repository.db
        try:
            source = self.document_repository.find_source(kind=source_kind, uri=source_uri, checksum=checksum)
            if source is None:
                source = self.document_repository.create_source(kind=source_kind, uri=source_uri, checksum=checksum)
            entity = self.document_repository.create(
                collection_id=collection_id,
                source_id=source.id,
                title=title.strip(),
                content=parsed_content,
                checksum=checksum,
                mime_type=mime_type,
            )
            db.commit()
            db.refresh(entity)
            return entity
        except IntegrityError as exc:
            db.rollback()
            raise ConflictException('Document already exists in collection', code='document_duplicate') from exc
        except Exception:
            db.rollback()
            raise
