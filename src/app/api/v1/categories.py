from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/categories")

class CategoryReq(BaseModel):
    name: str

@router.post("")
def create_category(payload: CategoryReq):
    return {"id": 1, "name": payload.name}

@router.get("")
def list_categories():
    return [{"id": 1, "name": "demo"}]

@router.patch("/{category_id}")
def update_category(category_id: int, payload: CategoryReq):
    return {"id": category_id, "name": payload.name}

@router.delete("/{category_id}")
def delete_category(category_id: int):
    return {"ok": True, "deletedId": category_id}
