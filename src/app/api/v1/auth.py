from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from sqlalchemy import select
import httpx

from app.db.session import get_db
from app.core.config import settings
from app.core.errors import AppError
from app.core.security import (
    hash_password, verify_password,
    create_access_token, create_refresh_token,
    decode_refresh_token,
)
from app.models.user import User, UserStatus, UserRole
from app.schemas.auth import RegisterReq, LoginReq, TokenRes, RefreshReq, FirebaseLoginReq
from app.core.firebase import verify_id_token

router = APIRouter(prefix="/auth")


@router.post("/register", response_model=TokenRes)
def register(req: RegisterReq, db: Session = Depends(get_db)):
    exists = db.scalar(select(User).where(User.email == req.email))
    if exists:
        raise AppError(409, "DUPLICATE_RESOURCE", "이미 사용 중인 이메일입니다.", {"email": "duplicate"})

    user = User(
        email=req.email,
        password_hash=hash_password(req.password),
        nickname=req.nickname,
        role=UserRole.USER,
        status=UserStatus.ACTIVE,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    access = create_access_token(str(user.id), user.role.value)
    refresh = create_refresh_token(str(user.id), user.role.value)
    return TokenRes(accessToken=access, refreshToken=refresh)


@router.post("/login", response_model=TokenRes)
def login(req: LoginReq, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == req.email))
    if not user or not verify_password(req.password, user.password_hash):
        raise AppError(401, "UNAUTHORIZED", "이메일 또는 비밀번호가 올바르지 않습니다.")

    if user.status != UserStatus.ACTIVE:
        raise AppError(403, "FORBIDDEN", "비활성화된 계정입니다.")

    access = create_access_token(str(user.id), user.role.value)
    refresh = create_refresh_token(str(user.id), user.role.value)
    return TokenRes(accessToken=access, refreshToken=refresh)


@router.post("/refresh", response_model=TokenRes)
def refresh(req: RefreshReq):
    payload = decode_refresh_token(req.refreshToken)
    if payload.get("type") != "refresh":
        raise AppError(401, "UNAUTHORIZED", "Refresh token이 아닙니다.")

    sub = payload.get("sub")
    role = payload.get("role")
    if not sub or not role:
        raise AppError(401, "UNAUTHORIZED", "토큰 payload가 올바르지 않습니다.")

    access = create_access_token(sub, role)
    refresh_token = create_refresh_token(sub, role)
    return TokenRes(accessToken=access, refreshToken=refresh_token)


@router.post("/logout")
def logout():
    return {"ok": True}


# ---------- Google OAuth ----------
@router.get("/google/login")
def google_login():
    if not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_REDIRECT_URI:
        raise AppError(500, "INTERNAL_SERVER_ERROR", "Google OAuth 환경변수가 설정되지 않았습니다.")

    url = (
        "https://accounts.google.com/o/oauth2/v2/auth"
        f"?client_id={settings.GOOGLE_CLIENT_ID}"
        f"&redirect_uri={settings.GOOGLE_REDIRECT_URI}"
        "&response_type=code"
        "&scope=openid%20email%20profile"
        "&access_type=offline"
        "&prompt=consent"
    )
    return {"authUrl": url}


@router.get("/google/callback", response_model=TokenRes)
async def google_callback(code: str, db: Session = Depends(get_db)):
    if not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_CLIENT_SECRET or not settings.GOOGLE_REDIRECT_URI:
        raise AppError(500, "INTERNAL_SERVER_ERROR", "Google OAuth 환경변수가 설정되지 않았습니다.")

    token_url = "https://oauth2.googleapis.com/token"
    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.post(
            token_url,
            data={
                "code": code,
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "redirect_uri": settings.GOOGLE_REDIRECT_URI,
                "grant_type": "authorization_code",
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
    if resp.status_code != 200:
        raise AppError(401, "UNAUTHORIZED", "Google OAuth 토큰 교환 실패", {"status": resp.status_code})

    tokens = resp.json()
    if not tokens.get("access_token"):
        raise AppError(401, "UNAUTHORIZED", "Google access_token이 없습니다.")

    async with httpx.AsyncClient(timeout=10.0) as client:
        u = await client.get(
            "https://openidconnect.googleapis.com/v1/userinfo",
            headers={"Authorization": f"Bearer {tokens.get('access_token')}"},
        )
    if u.status_code != 200:
        raise AppError(401, "UNAUTHORIZED", "Google userinfo 조회 실패")

    info = u.json()
    email = info.get("email")
    name = info.get("name") or "google_user"

    if not email:
        raise AppError(401, "UNAUTHORIZED", "Google 계정 이메일을 가져오지 못했습니다.")

    user = db.scalar(select(User).where(User.email == email))
    if not user:
        user = User(
            email=email,
            password_hash=hash_password("SOCIAL_LOGIN_ONLY"),
            nickname=name[:50],
            role=UserRole.USER,
            status=UserStatus.ACTIVE,
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    access = create_access_token(str(user.id), user.role.value)
    refresh = create_refresh_token(str(user.id), user.role.value)
    return TokenRes(accessToken=access, refreshToken=refresh)


# ---------- Firebase Auth (서비스계정 검증) ----------
@router.post("/firebase", response_model=TokenRes)
def firebase_login(payload: FirebaseLoginReq, db: Session = Depends(get_db)):
    try:
        decoded = verify_id_token(payload.idToken)
    except Exception:
        raise AppError(401, "UNAUTHORIZED", "Firebase 토큰이 유효하지 않습니다.")

    email = decoded.get("email")
    name = decoded.get("name") or "firebase_user"

    # uid는 project마다 다를 수 있어도 보통 있음
    uid = decoded.get("uid")

    if not email:
        # email이 없으면 임시 이메일로 생성
        email = f"{uid or 'firebase'}@firebase.local"

    user = db.scalar(select(User).where(User.email == email))
    if not user:
        user = User(
            email=email,
            password_hash=hash_password("FIREBASE_LOGIN_ONLY"),
            nickname=name[:50],
            role=UserRole.USER,
            status=UserStatus.ACTIVE,
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    if user.status != UserStatus.ACTIVE:
        raise AppError(403, "FORBIDDEN", "비활성화된 계정")

    access = create_access_token(str(user.id), user.role.value)
    refresh = create_refresh_token(str(user.id), user.role.value)
    return TokenRes(accessToken=access, refreshToken=refresh)