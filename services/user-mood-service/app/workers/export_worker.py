from pathlib import Path

from app.db.session import SessionLocal
from app.models.anonymized_session import AnonymizedSession


def run(output_path: str = 'exports/anonymized_sessions.json') -> str:
    db = SessionLocal()
    try:
        rows = db.query(AnonymizedSession).all()
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        data = [
            {
                'id': row.id,
                'pseudonym_id': row.pseudonym_id,
                'original_session_ref': row.original_session_ref,
                'masked_payload': row.masked_payload,
                'created_at': row.created_at.isoformat(),
            }
            for row in rows
        ]
        Path(output_path).write_text(__import__('json').dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
        return output_path
    finally:
        db.close()
