from pydantic import BaseModel, EmailStr, Field


class RegisterReq(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=100)
    nickname: str = Field(min_length=1, max_length=50)


class LoginReq(BaseModel):
    email: EmailStr
    password: str


class RefreshReq(BaseModel):
    refreshToken: str


class FirebaseLoginReq(BaseModel):
    idToken: str


class TokenRes(BaseModel):
    accessToken: str
    refreshToken: str
    tokenType: str = "Bearer"