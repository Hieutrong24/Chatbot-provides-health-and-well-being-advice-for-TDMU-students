from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.profile import ProfileCreate, ProfileRead, ProfileUpdate
from app.services.profile_service import ProfileService

router = APIRouter()


@router.post("", response_model=ProfileRead)
def create_profile(payload: ProfileCreate, db: Session = Depends(get_db)):
    return ProfileService(db).create(payload)


@router.get("/{pseudonym_id}", response_model=ProfileRead)
def get_profile(pseudonym_id: str, db: Session = Depends(get_db)):
    return ProfileService(db).get(pseudonym_id)


@router.put("/{pseudonym_id}", response_model=ProfileRead)
def update_profile(pseudonym_id: str, payload: ProfileUpdate, db: Session = Depends(get_db)):
    return ProfileService(db).update(pseudonym_id, payload)