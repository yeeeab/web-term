from pydantic import BaseModel, Field


class TagCreateReq(BaseModel):
    name: str = Field(min_length=1, max_length=50)


class TagUpdateReq(BaseModel):
    name: str = Field(min_length=1, max_length=50)


class TagRes(BaseModel):
    id: int
    name: str
