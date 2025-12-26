from pydantic import BaseModel, Field


class SessionStartReq(BaseModel):
    note: str | None = Field(default=None, max_length=500)


class SessionStopReq(BaseModel):
    focusScore: int = Field(ge=1, le=5)
    note: str | None = Field(default=None, max_length=500)


class FocusSessionRes(BaseModel):
    id: int
    userId: int
    routineId: int
    status: str
    startedAt: str
    endedAt: str | None
    focusScore: int | None
    note: str | None
    createdAt: str
