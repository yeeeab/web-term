from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/bids")

class BidReq(BaseModel):
    itemId: int
    price: int

@router.post("")
def create_bid(payload: BidReq):
    return {"ok": True, "bidId": 1, **payload.model_dump()}

@router.get("")
def list_bids():
    return {"content": []}

@router.get("/{bid_id}")
def get_bid(bid_id: int):
    return {"id": bid_id, "itemId": 1, "price": 1000}

@router.delete("/{bid_id}")
def cancel_bid(bid_id: int):
    return {"ok": True, "cancelledId": bid_id}
