from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.core.exceptions import NotFoundError
from app.repositories.incident_repository import IncidentRepository
from app.schemas.incident import IncidentResponse

router = APIRouter()


@router.get("/{incident_id}", response_model=IncidentResponse)
def get_incident(incident_id: str, db: Session = Depends(get_db_session)) -> IncidentResponse:
    incident = IncidentRepository(db).get(incident_id)
    if incident is None:
        raise NotFoundError("Incident not found")
    return IncidentResponse.model_validate(incident)
