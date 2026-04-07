import secrets

from app.core.config import get_settings
from app.core.exceptions import AuthenticationError, NotFoundError, PolicyViolationError
from app.core.security import add_minutes, hash_password, sha256_text, utcnow, verify_password
from app.policies.password_policy import validate_password_strength
from app.repositories.password_reset_repository import PasswordResetRepository
from app.repositories.user_repository import UserRepository
from app.schemas.common import MessageOut
from app.schemas.password import ChangePasswordRequest, ForgotPasswordRequest, ResetPasswordRequest
from app.services.audit_service import AuditService
from app.services.mail_service import MailService
from app.utils.email_template_builder import build_reset_password_email


class PasswordService:
    def __init__(self, db):
        self.db = db
        self.users = UserRepository(db)
        self.resets = PasswordResetRepository(db)
        self.audit = AuditService(db)
        self.mail = MailService()
        self.settings = get_settings()

    async def forgot_password(self, payload: ForgotPasswordRequest, request=None) -> MessageOut:
        user = await self.users.get_by_email(payload.email.lower().strip())
        if user is None:
            return MessageOut(message='If the account exists, a reset email has been prepared', timestamp=utcnow())
        raw_token = secrets.token_urlsafe(40)
        await self.resets.create(user_id=user.id, token_hash=sha256_text(raw_token), expires_at=add_minutes(self.settings.password_reset_expire_minutes))
        reset_url, text_body, html_body = build_reset_password_email(user.full_name, raw_token)
        await self.mail.send(user.email, 'Reset your TDMU password', text_body=text_body, html_body=html_body)
        await self.db.commit()
        await self.audit.log(request, 'password_forgot', 'success', user_id=user.id)
        return MessageOut(message='If the account exists, a reset email has been prepared', timestamp=utcnow())

    async def reset_password(self, payload: ResetPasswordRequest, request=None) -> MessageOut:
        validate_password_strength(payload.new_password)
        record = await self.resets.get_by_hash(sha256_text(payload.token))
        if record is None or record.used_at is not None or record.expires_at <= utcnow():
            raise AuthenticationError('Invalid or expired password reset token')
        user = await self.users.get_by_id(record.user_id)
        if user is None:
            raise NotFoundError('User not found')
        user.password_hash = hash_password(payload.new_password)
        record.used_at = utcnow()
        await self.db.commit()
        await self.audit.log(request, 'password_reset', 'success', user_id=user.id)
        return MessageOut(message='Password reset successfully', timestamp=utcnow())

    async def change_password(self, user_id, payload: ChangePasswordRequest, request=None) -> MessageOut:
        validate_password_strength(payload.new_password)
        user = await self.users.get_by_id(user_id)
        if user is None:
            raise NotFoundError('User not found')
        if not verify_password(payload.current_password, user.password_hash):
            raise AuthenticationError('Current password is incorrect')
        if payload.current_password == payload.new_password:
            raise PolicyViolationError('New password must be different from current password')
        user.password_hash = hash_password(payload.new_password)
        await self.db.commit()
        await self.audit.log(request, 'password_change', 'success', user_id=user.id)
        return MessageOut(message='Password changed successfully', timestamp=utcnow())
