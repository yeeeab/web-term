from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.schemas.user import MeRes
from app.models.user import User

router = APIRouter()

@router.get("/me", response_model=MeRes)
def me(user: User = Depends(get_current_user)):
    return MeRes(
        id=user.id,
        email=user.email,
        nickname=user.nickname,
        role=user.role,
        status=user.status,
    )
