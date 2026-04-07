from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_principal
from app.schemas.common import UserPrincipal
from app.schemas.risk import RiskAnalyzeRequest
from app.services.gateway_risk_service import gateway_risk_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.post("/analyze", summary="Analyze mental health risk signals")
async def analyze_risk(
    payload: RiskAnalyzeRequest,
    request: Request,
    _: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    data = await gateway_risk_service.analyze(payload.text, session_id=f"risk:{principal.id}")
    data["subject_id"] = principal.id
    return success_response(data=data, request_id=request.state.request_id)
