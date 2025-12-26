from fastapi import APIRouter

router = APIRouter(prefix="/admin")

@router.get("/ping")
def admin_ping():
    return {"ok": True}

@router.get("/metrics")
def admin_metrics():
    return {"users": 0, "items": 0}

@router.post("/maintenance/on")
def maintenance_on():
    return {"ok": True, "maintenance": True}

@router.post("/maintenance/off")
def maintenance_off():
    return {"ok": True, "maintenance": False}
