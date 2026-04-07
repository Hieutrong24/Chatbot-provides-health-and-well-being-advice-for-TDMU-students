from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.session import SessionCreateRequest, SessionListResponse, SessionResponse
from app.services.session_service import SessionService

router = APIRouter()


@router.post("", response_model=SessionResponse)
def create_session(payload: SessionCreateRequest, db: Session = Depends(get_db)) -> SessionResponse:
    service = SessionService(db)
    item = service.create_session(payload)
    db.commit()
    db.refresh(item)
    return service._to_response(item)


@router.get("", response_model=SessionListResponse)
def list_sessions(
    user_id: str | None = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db),
) -> SessionListResponse:
    return SessionService(db).list_sessions(user_id=user_id, limit=limit, offset=offset)


@router.get("/{session_id}", response_model=SessionResponse)
def get_session(session_id: str, db: Session = Depends(get_db)) -> SessionResponse:
    service = SessionService(db)
    session = service.get_session(session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return service._to_response(session)


@router.delete("/{session_id}")
def delete_session(session_id: str, db: Session = Depends(get_db)) -> dict:
    deleted = SessionService(db).delete_session(session_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"deleted": True}
