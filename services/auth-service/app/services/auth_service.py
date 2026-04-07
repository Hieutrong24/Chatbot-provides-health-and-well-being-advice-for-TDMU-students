from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.exceptions import AuthenticationError, ConflictError, NotFoundError
from app.core.rate_limit import check_rate_limit
from app.core.security import hash_password, sha256_text, utcnow, verify_password
from app.policies.account_policy import assert_account_can_login
from app.policies.email_policy import normalize_email
from app.policies.login_policy import ensure_login_not_locked
from app.policies.password_policy import validate_password_strength
from app.repositories.login_attempt_repository import LoginAttemptRepository
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.repositories.user_identity_link_repository import UserIdentityLinkRepository
from app.repositories.user_repository import UserRepository
from app.schemas.admin import AdminUserListOut, SetAccountStatusRequest
from app.schemas.auth import AuthenticatedUserOut, LoginRequest, LogoutRequest, RegisterRequest, UserOut
from app.schemas.common import MessageOut
from app.schemas.token import RefreshTokenRequest, TokenPairOut
from app.services.audit_service import AuditService
from app.services.identity_link_service import IdentityLinkService
from app.services.token_service import TokenService
from app.services.verification_service import VerificationService


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.settings = get_settings()
        self.users = UserRepository(db)
        self.attempts = LoginAttemptRepository(db)
        self.links = UserIdentityLinkRepository(db)
        self.refresh_repo = RefreshTokenRepository(db)
        self.audit = AuditService(db)
        self.identity_service = IdentityLinkService(db)
        self.token_service = TokenService(db)
        self.verification_service = VerificationService(db)

    async def register(self, payload: RegisterRequest, request=None) -> UserOut:
        email_normalized = normalize_email(payload.email)
        await check_rate_limit(f"register:{email_normalized}")
        validate_password_strength(payload.password)

        existing = await self.users.get_by_email(email_normalized)
        if existing is not None:
            raise ConflictError("Email already registered")

        role = "admin" if email_normalized in self.settings.admin_emails else payload.role

        user = await self.users.create(
            email=payload.email.strip(),
            password_hash=hash_password(payload.password),
            full_name=payload.full_name.strip(),
            role=role,
            account_status="active",
            is_email_verified=False,
            metadata_json={"channel": payload.channel, "locale": payload.locale},
        )

        link = await self.identity_service.ensure_identity_link(
            user.id,
            locale=payload.locale,
            channel=payload.channel,
        )

        await self.audit.log(
            request,
            "register",
            "success",
            user_id=user.id,
            anonymous_user_id=link.anonymous_user_id,
        )

        await self.db.commit()

        if payload.send_verification_email:
            try:
                await self.verification_service.send_verification_email(user.id, request=request)
            except Exception:
                pass

        return UserOut.model_validate(user)

    async def login(self, payload: LoginRequest, request=None) -> TokenPairOut:
        email_normalized = normalize_email(payload.email)
        await check_rate_limit(f"login:{email_normalized}")
        await ensure_login_not_locked(self.attempts, email_normalized)

        user = await self.users.get_by_email(email_normalized)
        if user is None or not verify_password(payload.password, user.password_hash):
            await self.attempts.create(
                email_normalized=email_normalized,
                ip_hash=sha256_text(request.client.host) if request and request.client else None,
                was_successful=False,
                failure_reason="invalid_credentials",
            )
            await self.db.commit()
            raise AuthenticationError("Invalid credentials")

        assert_account_can_login(user)

        user.last_login_at = utcnow()

        await self.attempts.create(
            email_normalized=email_normalized,
            ip_hash=sha256_text(request.client.host) if request and request.client else None,
            was_successful=True,
        )

        token_pair = await self.token_service.issue(
            user,
            request=request,
            device_label=payload.device_label,
        )

        link = await self.links.get_by_user_id(user.id)

        await self.audit.log(
            request,
            "login_success",
            "success",
            user_id=user.id,
            anonymous_user_id=link.anonymous_user_id if link else None,
        )

        await self.db.commit()
        return token_pair

    async def refresh(self, payload: RefreshTokenRequest, request=None) -> TokenPairOut:
        record = await self.refresh_repo.get_by_hash(sha256_text(payload.refresh_token))
        if record is None or record.revoked_at is not None or record.expires_at <= utcnow():
            raise AuthenticationError("Invalid or expired refresh token")

        user = await self.users.get_by_id(record.user_id)
        if user is None:
            raise AuthenticationError("User not found for refresh token")

        record.revoked_at = utcnow()

        token_pair = await self.token_service.issue(
            user,
            request=request,
            device_label=payload.device_label or record.device_label,
        )

        record.replaced_by_token_id = token_pair.session_id

        await self.audit.log(
            request,
            "refresh",
            "success",
            user_id=user.id,
            details={
                "old_session_id": str(record.id),
                "new_session_id": str(token_pair.session_id),
            },
        )

        await self.db.commit()
        return token_pair

    async def logout(self, user_id, payload: LogoutRequest, request=None) -> MessageOut:
        if payload.revoke_all:
            await self.refresh_repo.revoke_all(user_id, revoked_at=utcnow())
        else:
            await self.token_service.revoke(
                user_id,
                refresh_token=payload.refresh_token,
                session_id=payload.session_id,
            )

        await self.audit.log(request, "logout", "success", user_id=user_id)
        await self.db.commit()
        return MessageOut(message="Logged out successfully", timestamp=utcnow())

    async def me(self, user_id) -> AuthenticatedUserOut:
        user = await self.users.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User not found")

        link = await self.links.get_by_user_id(user.id)
        payload = UserOut.model_validate(user).model_dump()
        payload["anonymous_user_id"] = getattr(link, "anonymous_user_id", None)
        return AuthenticatedUserOut.model_validate(payload)

    async def admin_list_users(self, status: str | None, limit: int) -> AdminUserListOut:
        items = await self.users.list_users(status=status, limit=limit)
        return AdminUserListOut(items=[UserOut.model_validate(item) for item in items])

    async def admin_set_status(
        self,
        admin_user_id,
        target_user_id,
        payload: SetAccountStatusRequest,
        request=None,
    ) -> MessageOut:
        user = await self.users.get_by_id(target_user_id)
        if user is None:
            raise NotFoundError("User not found")

        if payload.status not in {"active", "blocked", "disabled", "deleted"}:
            raise AuthenticationError("Unsupported account status")

        user.account_status = payload.status

        await self.audit.log(
            request,
            "account_status_change",
            "success",
            user_id=target_user_id,
            details={
                "admin_user_id": str(admin_user_id),
                "status": payload.status,
            },
        )

        await self.db.commit()
        return MessageOut(message="Account status updated", timestamp=utcnow())