from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.anonymized_session import AnonymizedSession
from app.utils.pii_masker import mask_pii
from app.utils.pseudonymizer import generate_pseudonym


class AnonymizationService:
    def __init__(self, db: Session):
        self.db = db

    def anonymize_payload(self, session_ref: str, raw_text: str):
        existing = self.db.scalar(
            select(AnonymizedSession).where(
                AnonymizedSession.original_session_ref == session_ref
            )
        )
        if existing is not None:
            return existing

        pseudonym_id = generate_pseudonym(session_ref)
        masked = mask_pii(raw_text)

        entity = AnonymizedSession(
            pseudonym_id=pseudonym_id,
            original_session_ref=session_ref,
            masked_payload=masked,
        )

        try:
            self.db.add(entity)
            self.db.commit()
            self.db.refresh(entity)
            return entity
        except IntegrityError:
            self.db.rollback()
            existing = self.db.scalar(
                select(AnonymizedSession).where(
                    AnonymizedSession.original_session_ref == session_ref
                )
            )
            if existing is not None:
                return existing
            raise