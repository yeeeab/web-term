from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.session import get_db
from app.api.deps import require_admin
from app.core.errors import AppError
from app.models.tag import Tag
from app.schemas.tag import TagCreateReq, TagUpdateReq, TagRes

router = APIRouter(prefix="/tags")


@router.post("", response_model=TagRes)
def create_tag(payload: TagCreateReq, db: Session = Depends(get_db), _=Depends(require_admin)):
    exists = db.scalar(select(Tag).where(Tag.name == payload.name))
    if exists:
        raise AppError(409, "DUPLICATE_RESOURCE", "이미 존재하는 태그입니다.")
    t = Tag(name=payload.name)
    db.add(t)
    db.commit()
    db.refresh(t)
    return TagRes(id=t.id, name=t.name)


@router.get("", response_model=list[TagRes])
def list_tags(db: Session = Depends(get_db)):
    rows = db.scalars(select(Tag).order_by(Tag.name.asc())).all()
    return [TagRes(id=t.id, name=t.name) for t in rows]


@router.patch("/{tag_id}", response_model=TagRes)
def update_tag(tag_id: int, payload: TagUpdateReq, db: Session = Depends(get_db), _=Depends(require_admin)):
    t = db.get(Tag, tag_id)
    if not t:
        raise AppError(404, "RESOURCE_NOT_FOUND", "태그를 찾을 수 없습니다.")
    t.name = payload.name
    db.commit()
    db.refresh(t)
    return TagRes(id=t.id, name=t.name)


@router.delete("/{tag_id}")
def delete_tag(tag_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    t = db.get(Tag, tag_id)
    if not t:
        raise AppError(404, "RESOURCE_NOT_FOUND", "태그를 찾을 수 없습니다.")
    db.delete(t)
    db.commit()
    return {"ok": True}
