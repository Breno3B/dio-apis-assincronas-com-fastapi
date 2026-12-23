from datetime import UTC, datetime

from pydantic import BaseModel


class PostIn(BaseModel):
    title: str
    date: datetime = datetime.now(UTC)
    active: bool = False
    author: str
