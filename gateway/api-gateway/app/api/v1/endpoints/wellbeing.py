from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_consented_principal
from app.schemas.common import UserPrincipal
from app.services.gateway_wellbeing_service import gateway_wellbeing_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.get("/insights", summary="Get wellbeing insights")
async def wellbeing_insights(
    request: Request,
    _: Response,
    principal: UserPrincipal = Depends(get_consented_principal),
):
    data = await gateway_wellbeing_service.get_insights(principal.id)
    return success_response(data=data, request_id=request.state.request_id)
