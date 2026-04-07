from fastapi import APIRouter, Depends

from app.api.deps import get_screening_service
from app.schemas.screening import ScreeningRequest, ScreeningResponse
from app.services.screening_service import ScreeningService

router = APIRouter()


@router.post("", response_model=ScreeningResponse)
def screen_message(
    payload: ScreeningRequest,
    service: ScreeningService = Depends(get_screening_service),
) -> ScreeningResponse:
    return service.screen(payload)
