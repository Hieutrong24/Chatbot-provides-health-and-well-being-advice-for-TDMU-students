from pydantic import BaseModel

from app.schemas.auth import UserOut


class SetAccountStatusRequest(BaseModel):
    status: str


class AdminUserListOut(BaseModel):
    items: list[UserOut]
