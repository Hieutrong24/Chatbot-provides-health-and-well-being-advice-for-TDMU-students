from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.chat import ChatReply, ChatRequest
from app.services.chat_orchestrator import ChatOrchestrator

router = APIRouter()


@router.post("", response_model=ChatReply)
def send_message(payload: ChatRequest, db: Session = Depends(get_db)) -> ChatReply:
    if not payload.message or len(payload.message.strip()) == 0:
        raise HTTPException(status_code=400, detail="Message is empty")

    if len(payload.message) > 2000:
        raise HTTPException(status_code=400, detail="Message too long")

    try:
        return ChatOrchestrator(db).handle_message(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")