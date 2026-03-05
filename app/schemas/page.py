from pydantic.mypy import ModelConfigData
from pydantic import BaseModel


class PageCreate(BaseModel):
    title: str
    content: str


class PageUpdate(BaseModel):
    title: str | None = None
    content: str | None = None


class PageOut(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    page_links: list[int] = []
    tags: list[str] = []

    model_config = ModelConfigData(from_attributes=True)
