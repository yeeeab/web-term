from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette.status import HTTP_409_CONFLICT, HTTP_401_UNAUTHORIZED

from app.api.deps import get_db
from app.schemas.auth import RegisterReq, LoginReq, TokenRes
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token, decode_token
from app.models.user import User

router = APIRouter()

@router.post("/register", response_model=TokenRes)
def register(req: RegisterReq, db: Session = Depends(get_db)):
    exists = db.query(User).filter(User.email == req.email).first()
    if exists:
        raise HTTPException(HTTP_409_CONFLICT, "Email already exists")
    user = User(
        email=req.email,
        password_hash=hash_password(req.password),
        nickname=req.nickname,
        role="USER",
        status="ACTIVE",
    )
    db.add(user)
    db.commit()

    access = create_access_token(sub=req.email, role="USER")
    refresh = create_refresh_token(sub=req.email, role="USER")
    return TokenRes(accessToken=access, refreshToken=refresh)

@router.post("/login", response_model=TokenRes)
def login(req: LoginReq, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(HTTP_401_UNAUTHORIZED, "Invalid credentials")

    access = create_access_token(sub=user.email, role=user.role)
    refresh = create_refresh_token(sub=user.email, role=user.role)
    return TokenRes(accessToken=access, refreshToken=refresh)

@router.post("/refresh", response_model=TokenRes)
def refresh(refreshToken: str, db: Session = Depends(get_db)):
    # refreshToken을 body json으로 받고 싶으면 schema로 바꾸면 됨(나중에 확장)
    try:
        payload = decode_token(refreshToken)
    except ValueError:
        raise HTTPException(HTTP_401_UNAUTHORIZED, "Invalid refresh token")

    if payload.get("type") != "refresh":
        raise HTTPException(HTTP_401_UNAUTHORIZED, "Invalid token type")

    email = payload.get("sub")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(HTTP_401_UNAUTHORIZED, "User not found")

    access = create_access_token(sub=user.email, role=user.role)
    refresh2 = create_refresh_token(sub=user.email, role=user.role)
    return TokenRes(accessToken=access, refreshToken=refresh2)
