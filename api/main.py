from pathlib import Path
from typing import Optional
import json
import random

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR.parent / "templates"))

DEFAULT_LANG = "en"
LOCALES = {
    path.stem: json.loads(path.read_text(encoding="utf-8"))
    for path in sorted((BASE_DIR.parent / "locales").glob("*.json"))
}


def elegir_idioma(accept_language: str, forzado: Optional[str] = None) -> str:
    """Elige el idioma: ?lang= si es válido; si no, el primero de la lista del
    navegador (por orden de preferencia) que tengamos traducido; si no hay
    ninguno, inglés.

    Ejemplos: "fr, es;q=0.5" → es · "fr, en;q=0.8, es;q=0.5" → en · "fr, de" → en.
    """
    if forzado and forzado.lower() in LOCALES:
        return forzado.lower()

    preferencias = []
    for orden, parte in enumerate(accept_language.split(",")):
        etiqueta, _, params = parte.strip().partition(";")
        q = 1.0
        for param in params.split(";"):
            clave, _, valor = param.strip().partition("=")
            if clave == "q":
                try:
                    q = float(valor)
                except ValueError:
                    q = 0.0
        if etiqueta and q > 0:
            preferencias.append((-q, orden, etiqueta.split("-")[0].lower()))

    for _, _, idioma in sorted(preferencias):
        if idioma in LOCALES:
            return idioma
    return DEFAULT_LANG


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
def index(request: Request, lang: Optional[str] = None):
    idioma = elegir_idioma(request.headers.get("accept-language", ""), lang)
    response = templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "tiradas": roll_stats(),
            "lang": idioma,
            "tr": LOCALES[idioma],
        },
    )
    response.headers["Content-Language"] = idioma
    response.headers["Vary"] = "Accept-Language"
    return response


@app.get("/roll")
def roll():
    tiradas = roll_stats()
    return {"resultados": [t["total"] for t in tiradas], "tiradas": tiradas}
