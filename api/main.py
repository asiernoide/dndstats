from pathlib import Path
import random

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR.parent / "templates"))


def modificador(valor: int) -> int:
    return (valor - 10) // 2


def tirar_atributo() -> dict:
    """Tira 4d6 y descarta el dado más bajo."""
    dados = [random.randint(1, 6) for _ in range(4)]
    descartado = dados.index(min(dados))
    total = sum(dados) - dados[descartado]
    return {
        "dados": dados,
        "descartado": descartado,
        "total": total,
        "modificador": modificador(total),
    }


def roll_stats() -> list[dict]:
    return [tirar_atributo() for _ in range(6)]


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"tiradas": roll_stats()},
    )


@app.get("/roll")
def roll():
    tiradas = roll_stats()
    return {"resultados": [t["total"] for t in tiradas], "tiradas": tiradas}
