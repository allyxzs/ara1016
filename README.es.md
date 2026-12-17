# ARA 1016 — Guía de Clima Urbano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo de ARA 1016](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo de ARA 1016">

> **Recorra el sendero de decisión — sombra, techo verde, drenaje, confort térmico — y salga con un plan clasificado para su plaza.**

ARA 1016 es un agente local y privado que orienta decisiones prácticas de clima urbano para un lugar pequeño: una plaza, un patio, un tramo de calle o un patio escolar. Usted describe el lugar en un perfil JSON cortito y él puntúa cuatro cosas de 0 a 100 — **sombra**, **techo verde**, **drenaje** y **confort térmico** — y después clasifica intervenciones concretas por **impacto, costo y esfuerzo**, ajustando por la sensibilidad al calor de los usuarios y el tamaño del presupuesto. Todo corre en su máquina, en inglés, portugués o español. Sin nube, sin cuenta, sin telemetría.

## Qué hace

- **Interfaz del sendero de decisión** — un dashboard oscuro de plaza arbolada (acento lima, tarjetas de vidrio) cuyo héroe es el propio sendero: cuatro paradas clicables, sombra → techo verde → drenaje → confort térmico, cada una explicando por qué importa antes de gastar nada.
- **Puntuaciones honestas** — la sombra llega a la nota máxima con ~40% de copa sobre caminos y bancos; un tramo de 60 m² de techo verde llega a la nota máxima; el drenaje combina su clasificación malo/ok/bueno con cuánto está sellada la superficie; el confort térmico mezcla sombra, techo verde, calor de la superficie y drenaje.
- **Recomendaciones clasificadas con justificación** — cada una de las cuatro categorías recibe una intervención (o una tarea de mantenimiento, cuando ya está bien), con impacto, nivel de costo (1–3), nivel de esfuerzo (1–3) y una prioridad que penaliza la obra cara cuando el presupuesto es corto.
- **Trilingüe en todo** — la página web es completa en EN/PT/ES, con selector visible, preferencia guardada e inglés por defecto; la CLI acepta `--lang en|pt|es`; los tres README son equivalentes.

## Ejemplo real (la demo incorporada)

`./bin/ara1016 demo` usa una plaza ficticia fija — asfalto, 12% de sombra, ningún techo verde, drenaje malo, usuarios sensibles al calor, presupuesto medio — e imprime (resumido, aquí traducido; la salida real sigue el `--lang`):

```json
{
  "scores": {"shade": 30.0, "green_roof": 0.0, "drainage": 16.0,
             "thermal_comfort": 15.1, "overall": 16.7},
  "verdict": "Lugar bajo estrés térmico: la sombra y el enfriamiento de la superficie van primero.",
  "recommendations": [
    {"rank": 1, "id": "thermal_comfort", "impact": 100.0, "cost_level": 2,
     "effort_level": 1, "priority": 33.3,
     "title": "Enfriar la superficie: pavimento claro, puntos de nebulización y bancos con sombra"},
    {"rank": 2, "id": "shade", "impact": 91.0, "cost_level": 1,
     "effort_level": 2, "priority": 30.3,
     "title": "Plantar y proteger árboles de sombra a lo largo del sendero"},
    {"rank": 3, "id": "drainage", "impact": 84.0, "cost_level": 2,
     "effort_level": 2, "priority": 21.0,
     "title": "Abrir franjas permeables y jardines de lluvia en los puntos bajos"},
    {"rank": 4, "id": "green_roof", "impact": 100.0, "cost_level": 3,
     "effort_level": 3, "priority": 10.4,
     "title": "Crear o ampliar un techo verde en el techo plano más cercano"}
  ]
}
```

Fíjese: el techo verde tiene impacto máximo, pero queda último — es la obra más cara y difícil, así que la prioridad divide el impacto entre costo + esfuerzo (y un presupuesto bajo lo penaliza aún más).

![Interfaz de ARA 1016](assets/print.png)

![Puntuaciones de la plaza demo](assets/grafico.svg)

## Cómo correrlo

Requiere Python 3.10+ (solo biblioteca estándar, cero dependencias).

```bash
./bin/ara1016 demo                      # demo offline determinística
./bin/ara1016 demo --lang es            # ... en español (o pt)
./bin/ara1016 guide exemplo/perfil.json # puntúe el perfil de su lugar
./bin/ara1016 grafico                   # regenera assets/grafico.svg
./bin/ara1016 serve                     # interfaz web en http://127.0.0.1:10160/
./bin/ara1016 --version
```

Un perfil es un objeto JSON pequeño:

```json
{"surface": "concrete", "shade_pct": 18, "green_roof_m2": 10,
 "drainage": "ok", "heat_sensitivity": "medium", "budget_level": "low"}
```

`surface` es uno de `asphalt|concrete|mixed|soil|grass`; `drainage` es `poor|ok|good`; `heat_sensitivity` y `budget_level` son `low|medium|high`.

## API (solo local, 127.0.0.1:10160)

| Endpoint | Descripción |
|---|---|
| `GET /` | Página trilingüe del sendero de decisión (inglés por defecto, selector EN/PT/ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1016", "porta": 10160}` |
| `GET /api/demo?lang=en\|pt\|es` | La demo ficticia fija, localizada |
| `POST /api/guide` | Cuerpo `{"profile": {...}, "lang": "es"}` (el perfil directo también funciona) → puntuaciones + recomendaciones clasificadas |

## Pruebas

```bash
make test    # unittest: núcleo, API, página y chequeos trilingües
make check   # pruebas + diff byte a byte de grafico.svg
make demo    # imprime la demo
make assets  # regenera print.png y demo.gif (requiere Pillow)
```

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:10160`, no hay peticiones externas, CDN, telemetría ni cuentas. El perfil de su lugar nunca sale de la máquina; los datos de la demo son ficticios y fijos.

## Límites honestos

Esto es una **heurística de planificación**, no un modelo climático. Las puntuaciones usan reglas simples y documentadas (40% de copa, 60 m² de techo verde, tablas de calor/escorrentía por superficie) y no saben nada sobre viento, humedad, suelo, especies de árboles, estructura de los edificios o normas de su ciudad. **No sustituye a un organismo oficial ni a un profesional del clima, el urbanismo o la salud** — úselo para ordenar una conversación y un primer presupuesto, y después valide con quienes firman árboles, techos, drenaje y salud pública en su ciudad.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Vea [LICENSE](LICENSE).
