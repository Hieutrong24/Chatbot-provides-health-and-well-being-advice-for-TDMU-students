from pydantic import BaseModel, EmailStr


class VerificationSendRequest(BaseModel):
    email: EmailStr | None = None


class VerificationConfirmRequest(BaseModel):
    token: str
