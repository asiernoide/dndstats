<img src="assets/icon.svg" width="96" alt="Logo de Tirada de atributos">

# Tirada de atributos · D&D

[![Demo en Vercel](https://img.shields.io/badge/demo-dndstats.vercel.app-000000?logo=vercel&logoColor=white)](https://dndstats.vercel.app)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-e8c26a)](LICENSE)

**▶ Pruébala en [dndstats.vercel.app](https://dndstats.vercel.app)**

Pequeña web para generar las **seis características iniciales** de un personaje de Dungeons & Dragons con el método clásico: **4d6, descartando el dado más bajo**.

Cada tirada se muestra con sus cuatro dados en 3D, el dado descartado tachado, la puntuación final y su modificador. Además, un resumen indica el total, la suma de modificadores y un veredicto sobre lo buena que ha sido la tirada.

## Características

- **Tirada 4d6 por característica:** se tiran cuatro dados de seis caras, se descarta el más bajo y se suman los otros tres. Se repite seis veces.
- **Dados 3D animados** con [three.js](https://threejs.org/) que muestran la cara real de cada resultado. Si three.js no carga, se dibujan con CSS.
- **Modificador** de cada puntuación y color según su valor: violeta si es alta (16 o más) y rojizo si es baja (8 o menos).
- **Resumen** con el total (sobre 108), la suma de modificadores y un veredicto: Legendaria, Heroica, Sólida, Modesta o Aciaga.
- **Ayuda «Cómo funciona»** en tres pasos, con una demo animada del método y la tabla de modificadores.
- **Diseño responsive y sin scroll** en escritorio, móvil vertical y móvil horizontal.
- **Bilingüe (inglés y español):** la página se muestra en el idioma del navegador (cabecera `Accept-Language`): se usa el primero de su lista de preferencias que sea inglés o español y, si no aparece ninguno, sale en inglés, que es el idioma por defecto. Se puede forzar con `?lang=en` o `?lang=es`, o con el enlace del pie.
- **Accesible:** respeta `prefers-reduced-motion`, se maneja con teclado y anuncia los resultados a lectores de pantalla.

## Cómo se calculan las tiradas

| Paso | Qué ocurre |
| --- | --- |
| 1 | Se tiran 4d6. |
| 2 | Se descarta el dado más bajo. |
| 3 | Se suman los tres restantes, lo que da un valor entre 3 y 18. |
| 4 | Se repite seis veces, una por característica (FUE, DES, CON, INT, SAB, CAR). |

El **modificador** se obtiene restando 10 a la puntuación, dividiendo entre 2 y redondeando hacia abajo:

| Puntuación | 3 | 4–5 | 6–7 | 8–9 | 10–11 | 12–13 | 14–15 | 16–17 | 18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Modificador | −4 | −3 | −2 | −1 | +0 | +1 | +2 | +3 | +4 |

El veredicto compara el total de las seis tiradas con la media esperada, que ronda los 73 puntos.

## Tecnologías

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/) con plantillas [Jinja2](https://jinja.palletsprojects.com/), servido con [Uvicorn](https://www.uvicorn.org/).
- **Frontend:** HTML, CSS y JavaScript sin frameworks, todo en una sola plantilla. Los dados usan three.js desde jsDelivr. Usa las fuentes Cinzel y EB Garamond de Google Fonts.

## Ejecutar en local

Requiere **Python 3.9 o superior**.

```bash
git clone https://github.com/asiernoide/dndstats.git
cd dndstats
pip install -r requirements.txt
uvicorn api.main:app --reload
```

Después abre <http://localhost:8000> en el navegador.

## Despliegue

La web está desplegada en **[Vercel](https://vercel.com/)**, en <https://dndstats.vercel.app>.

El proyecto de Vercel está vinculado a este repositorio de GitHub. Cada commit que llega a la rama `master` lanza un despliegue automático, así que la web se actualiza sola, sin pasos manuales.

## API

| Método | Ruta | Descripción |
| --- | --- | --- |
| `GET` | `/` | Página web con una tirada inicial ya calculada. Acepta `?lang=en` o `?lang=es` para forzar el idioma. |
| `GET` | `/roll` | Nueva tirada en formato JSON. |

Ejemplo de respuesta de `/roll`:

```json
{
  "resultados": [14, 12, 15, 9, 13, 11],
  "tiradas": [
    { "dados": [5, 2, 4, 5], "descartado": 1, "total": 14, "modificador": 2 },
    ...
  ]
}
```

- `resultados`: las seis puntuaciones finales. Se mantiene por compatibilidad.
- `tiradas`: el detalle de cada característica.
  - `dados`: los cuatro dados tirados.
  - `descartado`: la posición (0–3) del dado descartado.
  - `total`: la puntuación final.
  - `modificador`: el modificador de esa puntuación.

## Estructura del proyecto

```text
dndstats/
├── api/
│   └── main.py          # Aplicación FastAPI, lógica de las tiradas y elección de idioma
├── locales/
│   ├── en.json          # Textos en inglés (idioma por defecto)
│   └── es.json          # Textos en español
├── templates/
│   └── index.html       # Interfaz (HTML, CSS y JS)
└── requirements.txt
```

## Licencia

Distribuido bajo la licencia [MIT](LICENSE).
