import secrets

from app.core.config import get_settings
from app.core.exceptions import AuthenticationError, NotFoundError, PolicyViolationError
from app.core.security import add_hours, sha256_text, utcnow
from app.repositories.email_verification_repository import EmailVerificationRepository
from app.repositories.user_repository import UserRepository
from app.schemas.common import MessageOut
from app.schemas.verification import VerificationConfirmRequest, VerificationSendRequest
from app.services.audit_service import AuditService
from app.services.mail_service import MailService
from app.utils.email_template_builder import build_verification_email


class VerificationService:
    def __init__(self, db):
        self.db = db
        self.users = UserRepository(db)
        self.repo = EmailVerificationRepository(db)
        self.audit = AuditService(db)
        self.mail = MailService()
        self.settings = get_settings()

    async def send_verification_email(self, user_id, payload: VerificationSendRequest | None = None, request=None) -> MessageOut:
        user = await self.users.get_by_id(user_id)
        if user is None:
            raise NotFoundError('User not found')
        if user.is_email_verified:
            return MessageOut(message='Email already verified', timestamp=utcnow())
        raw_token = secrets.token_urlsafe(40)
        await self.repo.create(user_id=user.id, token_hash=sha256_text(raw_token), expires_at=add_hours(self.settings.email_verification_expire_hours))
        verification_url, text_body, html_body = build_verification_email(user.full_name, raw_token)
        await self.mail.send(user.email, 'Verify your TDMU account', text_body=text_body, html_body=html_body)
        await self.db.commit()
        await self.audit.log(request, 'verification_send', 'success', user_id=user.id, details={'verification_url': verification_url})
        return MessageOut(message='Verification email prepared', timestamp=utcnow())

    async def confirm_email(self, payload: VerificationConfirmRequest, request=None) -> MessageOut:
        record = await self.repo.get_by_hash(sha256_text(payload.token))
        if record is None:
            raise AuthenticationError('Invalid verification token')
        if record.used_at is not None or record.expires_at <= utcnow():
            raise PolicyViolationError('Verification token has expired or was already used')
        user = await self.users.get_by_id(record.user_id)
        if user is None:
            raise NotFoundError('User not found')
        record.used_at = utcnow()
        user.is_email_verified = True
        await self.db.commit()
        await self.audit.log(request, 'verification_confirm', 'success', user_id=user.id)
        return MessageOut(message='Email verified successfully', timestamp=utcnow())
