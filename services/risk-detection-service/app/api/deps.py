from collections.abc import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.escalation_repository import EscalationRepository
from app.repositories.incident_repository import IncidentRepository
from app.repositories.signal_repository import SignalRepository
from app.services.escalation_service import EscalationService
from app.services.risk_engine import RiskEngine
from app.services.screening_service import ScreeningService


def get_db_session() -> Generator[Session, None, None]:
    yield from get_db()


def get_risk_engine() -> RiskEngine:
    return RiskEngine()


def get_screening_service(
    db: Session = Depends(get_db_session),
    risk_engine: RiskEngine = Depends(get_risk_engine),
) -> ScreeningService:
    return ScreeningService(
        db=db,
        risk_engine=risk_engine,
        signal_repository=SignalRepository(db),
        incident_repository=IncidentRepository(db),
    )


def get_escalation_service(db: Session = Depends(get_db_session)) -> EscalationService:
    return EscalationService(
        db=db,
        incident_repository=IncidentRepository(db),
        escalation_repository=EscalationRepository(db),
    )
