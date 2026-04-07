from sqlalchemy.orm import Session

from app.models.risk_signal import RiskSignal


class SignalRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> RiskSignal:
        entity = RiskSignal(**kwargs)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity
