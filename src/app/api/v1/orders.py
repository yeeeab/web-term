from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/orders")

class OrderReq(BaseModel):
    itemId: int
    price: int

@router.post("")
def create_order(payload: OrderReq):
    return {"ok": True, "orderId": 1, **payload.model_dump()}

@router.get("")
def list_orders():
    return {"content": []}

@router.get("/{order_id}")
def get_order(order_id: int):
    return {"id": order_id, "status": "PAID"}

@router.post("/{order_id}/cancel")
def cancel_order(order_id: int):
    return {"ok": True, "cancelledId": order_id}
