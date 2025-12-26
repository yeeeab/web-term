from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/watches")

class WatchReq(BaseModel):
    itemId: int

@router.post("")
def watch_item(payload: WatchReq):
    return {"ok": True, "watchId": 1, "itemId": payload.itemId}

@router.get("")
def list_watches():
    return {"content": []}

@router.delete("/{watch_id}")
def unwatch(watch_id: int):
    return {"ok": True, "deletedId": watch_id}
