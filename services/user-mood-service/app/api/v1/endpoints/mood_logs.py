from fastapi import APIRouter, Depends, Header, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.mood import MoodCreate, MoodRead
from app.services.mood_service import MoodService

router = APIRouter()


@router.post('', response_model=MoodRead)
def create_mood_log(payload: MoodCreate, db: Session = Depends(get_db)):
    return MoodService(db).create(payload)


@router.get('/entries', response_model=list[MoodRead])
def list_mood_entries(
    pseudonym_id: str | None = Query(default=None),
    x_pseudonym_id: str | None = Header(default=None, alias='X-Pseudonym-Id'),
    x_anonymous_user_id: str | None = Header(default=None, alias='X-Anonymous-User-Id'),
    db: Session = Depends(get_db),
):
    resolved_pseudonym_id = pseudonym_id or x_pseudonym_id or x_anonymous_user_id
    return MoodService(db).list_by_pseudonym(resolved_pseudonym_id)


@router.get('/{pseudonym_id}', response_model=list[MoodRead])
def list_mood_logs(pseudonym_id: str, db: Session = Depends(get_db)):
    return MoodService(db).list_by_pseudonym(pseudonym_id)
