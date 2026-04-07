from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.consent import ConsentCreate, ConsentRead
from app.services.consent_service import ConsentService

router = APIRouter()


@router.post('', response_model=ConsentRead)
def create_consent(payload: ConsentCreate, db: Session = Depends(get_db)):
    return ConsentService(db).create(payload)


@router.get('/{pseudonym_id}', response_model=ConsentRead)
def get_latest_consent(pseudonym_id: str, db: Session = Depends(get_db)):
    return ConsentService(db).get_latest(pseudonym_id)
