from datetime import UTC, datetime

from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

fake_db = [
    {
        "title": "Criando uma aplicação com Django",
        "date": datetime.now(UTC),
        "active": True,
    },
    {
        "title": "Criando uma aplicação com FastAPI",
        "date": datetime.now(UTC),
        "active": True,
    },
    {
        "title": "Criando uma aplicação com Flask",
        "date": datetime.now(UTC),
        "active": False,
    },
    {
        "title": "Criando uma aplicação com Starlette",
        "date": datetime.now(UTC),
        "active": True,
    },
]


class Post(BaseModel):
    title: str
    date: datetime = datetime.now(UTC)
    active: bool = False
    author: str


@app.post("/posts/", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    fake_db.append(post.model_dump())
    return post


@app.get("/posts/")
def read_posts(active: bool, limit: int, skip: int = 0):
    return [post for post in fake_db[skip : skip + limit] if post["active"] is active]

# @app.get("/posts/all/")
# def read_all_posts():
#     return fake_db

@app.get("/posts/{framework}")
def read_frameworkposts(framework: str):
    return {
        "posts": [
            {
                "title": f"Criando uma aplicação com {framework}",
                "date": datetime.now(UTC),
            },
            {
                "title": f"Criando uma API com {framework}",
                "date": datetime.now(UTC),
            },
        ]
    }
