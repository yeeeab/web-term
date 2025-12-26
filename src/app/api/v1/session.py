from fastapi import APIRouter

router = APIRouter(prefix="/sessions")

@router.post("/start")
def start_session():
    return {"id": 1, "status": "STARTED"}

@router.post("/{session_id}/stop")
def stop_session(session_id: int):
    return {"id": session_id, "status": "STOPPED"}

@router.get("")
def list_sessions():
    return {"content": []}

@router.get("/{session_id}")
def get_session(session_id: int):
    return {"id": session_id}
