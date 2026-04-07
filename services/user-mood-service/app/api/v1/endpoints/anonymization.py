from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.anonymization_service import AnonymizationService

router = APIRouter()


class AnonymizeRequest(BaseModel):
    session_ref: str = Field(min_length=3, max_length=128)
    raw_text: str = Field(min_length=1)


class AnonymizeResponse(BaseModel):
    id: int
    pseudonym_id: str
    original_session_ref: str
    masked_payload: str

    model_config = ConfigDict(from_attributes=True)


@router.post("", response_model=AnonymizeResponse)
def anonymize(payload: AnonymizeRequest, db: Session = Depends(get_db)):
    return AnonymizationService(db).anonymize_payload(payload.session_ref, payload.raw_text)