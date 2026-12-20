from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from pathlib import Path
from fastapi.staticfiles import StaticFiles

app = FastAPI()

BASE_DIR = Path(__file__).parent.resolve()
TEMPLATE_DIR = Path(BASE_DIR, "./templates")

static_dir = Path(BASE_DIR, './static')

templates = Jinja2Templates(directory = TEMPLATE_DIR)


app.mount('/static', StaticFiles(directory=static_dir), name='static')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=[
        "localhost",
        "127.0.0.1",
        "0.0.0.0",
        "shalom-api-v1.onrender.com",
    ],
)


@app.get("/", response_class = HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {})
