from pydantic import BaseModel, Field


class RoutineCreateReq(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    targetPerWeek: int = Field(default=3, ge=1, le=21)


class RoutineUpdateReq(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    targetPerWeek: int | None = Field(default=None, ge=1, le=21)
    isActive: bool | None = None


class RoutineRes(BaseModel):
    id: int
    userId: int
    title: str
    description: str | None
    targetPerWeek: int
    isActive: bool
    createdAt: str
    updatedAt: str
