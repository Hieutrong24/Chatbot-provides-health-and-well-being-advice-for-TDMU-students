from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.wellbeing import WellbeingRead
from app.services.wellbeing_service import WellbeingService

router = APIRouter()


@router.get("/{pseudonym_id}", response_model=WellbeingRead)
def get_wellbeing(pseudonym_id: str, db: Session = Depends(get_db)):
    return WellbeingService(db).get_latest(pseudonym_id)