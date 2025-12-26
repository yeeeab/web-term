from fastapi import APIRouter

router = APIRouter(prefix="/stats")

@router.get("/summary")
def summary():
    return {"total": 0}

@router.get("/daily")
def daily():
    return {"content": []}

@router.get("/top")
def top():
    return {"content": []}
