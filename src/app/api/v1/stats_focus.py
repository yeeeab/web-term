from fastapi import APIRouter

router = APIRouter(prefix="/stats/focus")

@router.get("/summary")
def focus_summary():
    return {"avgFocus": None}

@router.get("/daily")
def focus_daily():
    return {"content": []}

@router.get("/routines/top")
def focus_top_routines():
    return {"content": []}
