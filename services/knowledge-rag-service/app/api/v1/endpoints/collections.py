from fastapi import APIRouter, Depends, status

from app.api.deps import get_collection_service
from app.schemas.document import CollectionCreate, CollectionRead
from app.services.collection_service import CollectionService

router = APIRouter()


@router.post('', response_model=CollectionRead, status_code=status.HTTP_201_CREATED)
def create_collection(payload: CollectionCreate, service: CollectionService = Depends(get_collection_service)):
    return service.create_collection(name=payload.name, slug=payload.slug, description=payload.description)


@router.get('', response_model=list[CollectionRead])
def list_collections(service: CollectionService = Depends(get_collection_service)):
    return service.list_collections()
