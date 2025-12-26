from dataclasses import dataclass
from datetime import datetime, timezone
from fastapi import Request
from fastapi.responses import JSONResponse


@dataclass
class AppError(Exception):
    status: int
    code: str
    message: str
    details: dict | None = None


def error_response(req: Request, status: int, code: str, message: str, details: dict | None = None):
    return JSONResponse(
        status_code=status,
        content={
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "path": str(req.url.path),
            "status": status,
            "code": code,
            "message": message,
            "details": details or {},
        },
    )
