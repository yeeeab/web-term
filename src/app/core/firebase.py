import os
import firebase_admin
from firebase_admin import credentials, auth
from app.core.config import settings

_firebase_app = None

def init_firebase():
    global _firebase_app
    if _firebase_app:
        return _firebase_app

    path = settings.firebase_service_account_path
    if not path:
        return None

    if not os.path.exists(path):
        raise RuntimeError(f"Firebase service account not found: {path}")

    cred = credentials.Certificate(path)
    _firebase_app = firebase_admin.initialize_app(cred, {
        "projectId": settings.firebase_project_id
    } if settings.firebase_project_id else None)
    return _firebase_app

def verify_id_token(id_token: str) -> dict:
    init_firebase()
    decoded = auth.verify_id_token(id_token)
    return decoded
