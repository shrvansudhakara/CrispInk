from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parents[1]

app.mount("/static", StaticFiles(directory=ROOT_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "John Doe",
        "title": "Lorem Ipsum Velum",
        "content": (
            "Lorem ipsum velum, porta lacus ac mollis feugiat. Curabitur finibus "
            "justo eget sapien luctus, non varius nibh tempus."
        ),
        "date_posted": "December 21, 2026",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Mauris Pulvinar Urna",
        "content": (
            "Mauris pulvinar urna sed lectus gravida, in dictum eros pretium. "
            "Donec sodales felis at congue viverra, vel ornare ante."
        ),
        "date_posted": "December 22, 2026",
    },
]


@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"},
    )


@app.get("/api/posts")
def get_posts():
    return posts
