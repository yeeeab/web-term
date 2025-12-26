from pydantic import BaseModel, Field


class SessionCreateReq(BaseModel):
    routineId: int | None = None
    title: str = Field(min_length=1, max_length=120)
    note: str = Field(max_length=500, default="")
    focusLevel: int = Field(ge=1, le=5, default=3)
    distractions: int = Field(ge=0, le=1000, default=0)


class SessionUpdateReq(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    note: str | None = Field(default=None, max_length=500)
    focusLevel: int | None = Field(default=None, ge=1, le=5)
    distractions: int | None = Field(default=None, ge=0, le=1000)


class SessionRes(BaseModel):
    id: int
    userId: int
    routineId: int | None
    title: str
    note: str
    focusLevel: int
    distractions: int
    status: str
    startedAt: str
    endedAt: str | None
