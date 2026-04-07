from fastapi import APIRouter, Depends

from app.api.deps import get_escalation_service
from app.schemas.escalation import EscalationRequest, EscalationResponse
from app.services.escalation_service import EscalationService

router = APIRouter()


@router.post("", response_model=EscalationResponse)
def escalate(
    payload: EscalationRequest,
    service: EscalationService = Depends(get_escalation_service),
) -> EscalationResponse:
    return service.escalate(payload.incident_id, payload.channel, payload.note)
