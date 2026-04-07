from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.preference import PreferenceRead, PreferenceUpsert
from app.services.preference_service import PreferenceService

router = APIRouter()


@router.put("", response_model=PreferenceRead)
def upsert_preference(payload: PreferenceUpsert, db: Session = Depends(get_db)):
    return PreferenceService(db).upsert(payload)


@router.get("/{pseudonym_id}", response_model=PreferenceRead)
def get_preference(pseudonym_id: str, db: Session = Depends(get_db)):
    return PreferenceService(db).get(pseudonym_id)