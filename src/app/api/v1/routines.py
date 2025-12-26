from fastapi import APIRouter

router = APIRouter(prefix="/routines")

@router.post("")
def create_routine():
    return {"id": 1}

@router.get("")
def list_routines():
    return {"content": []}

@router.get("/{routine_id}")
def get_routine(routine_id: int):
    return {"id": routine_id}

@router.delete("/{routine_id}")
def delete_routine(routine_id: int):
    return {"ok": True, "deletedId": routine_id}
