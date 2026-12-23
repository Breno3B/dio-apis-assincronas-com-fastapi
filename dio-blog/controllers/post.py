from datetime import UTC, datetime

from fastapi import APIRouter, status
from schemas.post import PostIn
from views.post import PostOut

router = APIRouter(prefix="/posts", tags=["posts"])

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


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PostOut)
def create_post(post: PostIn):
    fake_db.append(post.model_dump())
    return post


@router.get("/", response_model=list[PostOut])
def read_posts(active: bool, limit: int, skip: int = 0):
    return [post for post in fake_db[skip : skip + limit] if post["active"] is active]


@router.get("/all/")
def read_all_posts():
    return fake_db


# @router.get("/posts/{framework}", response_model=list[PostOut])
# def read_frameworkposts(framework: str):
#     return {
#         "posts": [
#             {
#                 "title": f"Criando uma aplicação com {framework}",
#                 "date": datetime.now(UTC),
#             },
#             {
#                 "title": f"Criando uma API com {framework}",
#                 "date": datetime.now(UTC),
#             },
#         ]
#     }
