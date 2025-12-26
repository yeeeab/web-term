from fastapi import APIRouter, Query
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/items")

class ItemCreateReq(BaseModel):
    title: str
    description: Optional[str] = None
    start_price: int = 0

class ItemRes(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    start_price: int

@router.post("", response_model=ItemRes)
def create_item(payload: ItemCreateReq):
    return ItemRes(id=1, title=payload.title, description=payload.description, start_price=payload.start_price)

@router.get("", response_model=list[ItemRes])
def list_items(q: Optional[str] = Query(default=None)):
    return [ItemRes(id=1, title="demo-item", description=None, start_price=1000)]

@router.get("/{item_id}", response_model=ItemRes)
def get_item(item_id: int):
    return ItemRes(id=item_id, title="demo-item", description=None, start_price=1000)

@router.patch("/{item_id}", response_model=ItemRes)
def update_item(item_id: int, payload: ItemCreateReq):
    return ItemRes(id=item_id, title=payload.title, description=payload.description, start_price=payload.start_price)

@router.delete("/{item_id}")
def delete_item(item_id: int):
    return {"ok": True, "deletedId": item_id}

@router.post("/{item_id}/publish")
def publish_item(item_id: int):
    return {"ok": True, "itemId": item_id, "status": "PUBLISHED"}