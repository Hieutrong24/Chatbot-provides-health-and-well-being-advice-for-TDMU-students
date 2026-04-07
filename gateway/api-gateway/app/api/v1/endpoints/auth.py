from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_auth_user, get_principal
from app.core.config import get_settings
from app.schemas.auth import (
    ChangePasswordRequest,
    ConsentRequest,
    ForgotPasswordRequest,
    LoginRequest,
    LogoutRequest,
    RefreshTokenRequest,
    RegisterRequest,
    ResetPasswordRequest,
    VerificationConfirmRequest,
    VerificationSendRequest,
)
from app.schemas.common import UserPrincipal
from app.services.auth_service import auth_service
from app.services.gateway_auth_service import gateway_auth_service
from app.services.gateway_mood_service import gateway_mood_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.post("/register", summary="Register a new user")
async def register(payload: RegisterRequest, request: Request):
    user = await gateway_auth_service.register(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=user,
        message="User registered successfully",
        status_code=201,
        request_id=request.state.request_id,
    )


@router.post("/login", summary="Login and retrieve access token")
async def login(payload: LoginRequest, request: Request):
    data = await gateway_auth_service.login(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message="Login successful",
        request_id=request.state.request_id,
    )


@router.post("/refresh", summary="Refresh access token")
async def refresh(payload: RefreshTokenRequest, request: Request):
    data = await gateway_auth_service.refresh(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message="Token refreshed successfully",
        request_id=request.state.request_id,
    )


@router.post("/logout", summary="Logout current session or revoke sessions")
async def logout(
    payload: LogoutRequest,
    request: Request,
    _: UserPrincipal = Depends(get_auth_user),
):
    data = await gateway_auth_service.logout(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message=data.get("message", "Logged out successfully"),
        request_id=request.state.request_id,
    )


@router.get("/me", summary="Get current authenticated user")
async def me(request: Request, _: UserPrincipal = Depends(get_auth_user)):
    data = await gateway_auth_service.me(request)
    return success_response(
        data=data,
        request_id=request.state.request_id,
    )


@router.get("/sessions", summary="List active authenticated sessions")
async def list_sessions(request: Request, _: UserPrincipal = Depends(get_auth_user)):
    data = await gateway_auth_service.list_sessions(request)
    return success_response(data=data, request_id=request.state.request_id)


@router.delete("/sessions/{session_id}", summary="Revoke one authenticated session")
async def revoke_session(session_id: str, request: Request, _: UserPrincipal = Depends(get_auth_user)):
    data = await gateway_auth_service.revoke_session(session_id, request)
    return success_response(
        data=data,
        message=data.get("message", "Session revoked"),
        request_id=request.state.request_id,
    )


@router.delete("/sessions/revoke-all", summary="Revoke all authenticated sessions")
async def revoke_all_sessions(request: Request, _: UserPrincipal = Depends(get_auth_user)):
    data = await gateway_auth_service.revoke_all_sessions(request)
    return success_response(
        data=data,
        message=data.get("message", "All sessions revoked"),
        request_id=request.state.request_id,
    )


@router.post("/verify-email/send", summary="Send verification email")
async def send_verification_email(
    payload: VerificationSendRequest,
    request: Request,
    _: UserPrincipal = Depends(get_auth_user),
):
    data = await gateway_auth_service.send_verification(payload.model_dump(mode="json"), request)
    return success_response(
        data=data,
        message=data.get("message", "Verification email prepared"),
        request_id=request.state.request_id,
    )


@router.post("/verify-email/confirm", summary="Confirm verification token")
async def confirm_verification_email(payload: VerificationConfirmRequest, request: Request):
    data = await gateway_auth_service.confirm_verification(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message=data.get("message", "Email verified successfully"),
        request_id=request.state.request_id,
    )


@router.post("/password/forgot", summary="Request password reset")
async def forgot_password(payload: ForgotPasswordRequest, request: Request):
    data = await gateway_auth_service.forgot_password(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message=data.get("message", "If the account exists, a reset email has been prepared"),
        request_id=request.state.request_id,
    )


@router.post("/password/reset", summary="Reset password with token")
async def reset_password(payload: ResetPasswordRequest, request: Request):
    data = await gateway_auth_service.reset_password(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message=data.get("message", "Password reset successfully"),
        request_id=request.state.request_id,
    )


@router.post("/password/change", summary="Change current password")
async def change_password(
    payload: ChangePasswordRequest,
    request: Request,
    _: UserPrincipal = Depends(get_auth_user),
):
    data = await gateway_auth_service.change_password(payload.model_dump(mode="json"), request=request)
    return success_response(
        data=data,
        message=data.get("message", "Password changed successfully"),
        request_id=request.state.request_id,
    )


@router.post("/anonymous-session", summary="Create or restore anonymous session")
async def anonymous_session(request: Request, response: Response):
    existing = (
        request.headers.get("X-Anonymous-Session-Id")
        or request.cookies.get("anon_session_id")
    )

    if existing:
        record = auth_service.validate_anonymous_session(existing)
        request.state.anon_session_id = record["anon_session_id"]
    else:
        record = auth_service.create_anonymous_session()
        request.state.anon_session_id = record["anon_session_id"]

    response.set_cookie(
        key="anon_session_id",
        value=record["anon_session_id"],
        httponly=True,
        samesite="lax",
    )

    return success_response(
        data=record,
        request_id=request.state.request_id,
    )


@router.post("/consent", summary="Accept data consent for current subject")
async def accept_consent(
    payload: ConsentRequest,
    request: Request,
    response: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    settings = get_settings()
    consent = auth_service.record_consent(
        principal.id,
        payload.accepted,
        payload.policy_version,
    )

    pseudonym_id = principal.pseudonym_id
    if pseudonym_id is None:
        pseudonym_id = principal.id

    downstream = await gateway_mood_service.client.submit_consent(
        pseudonym_id=str(pseudonym_id),
        accepted=payload.accepted,
        consent_version=payload.policy_version,
        scope=settings.consent_scope,
    )

    data = {
        **consent.model_dump(mode="json"),
        "downstream": downstream,
    }
    return success_response(
        data=data,
        message="Consent recorded",
        request_id=request.state.request_id,
    )
