from pydantic import BaseModel, EmailStr, Field


class UserMeRes(BaseModel):
    id: int
    email: EmailStr
    nickname: str
    role: str
    status: str


class UserUpdateReq(BaseModel):
    nickname: str = Field(min_length=1, max_length=50)


class PasswordChangeReq(BaseModel):
    currentPassword: str = Field(min_length=1)
    newPassword: str = Field(min_length=6, max_length=100)