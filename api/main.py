from pathlib import Path
import random

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "../templates"))


def roll_stats() -> list[int]:
    resultados = []
    for _ in range(6):
        dados = [random.randint(1, 6) for _ in range(4)]
        dados.remove(min(dados))
        resultados.append(sum(dados))
    return resultados


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "resultados": roll_stats(),
        },
    )


@app.get("/roll")
def roll():
    return JSONResponse({"resultados": roll_stats()})