from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class PageRes(BaseModel, Generic[T]):
    content: list[T]
    page: int
    size: int
    totalElements: int
    totalPages: int
    sort: str