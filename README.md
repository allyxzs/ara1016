# ARA 1016 — Urban Climate Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1016 demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1016 logo">

> **Walk the decision trail — shade, green roof, drainage, thermal comfort — and leave with a ranked plan for your plaza.**

ARA 1016 is a local, private agent that guides practical urban-climate decisions for a small site: a plaza, courtyard, street segment or schoolyard. You describe the site in a tiny JSON profile and it scores four things from 0 to 100 — **shade**, **green roof**, **drainage** and **thermal comfort** — then ranks concrete interventions by **impact, cost and effort**, adjusted for how heat-sensitive the users are and how much budget you have. Everything runs on your machine, in English, Portuguese or Spanish. No cloud, no account, no telemetry.

## What it does

- **Decision trail UI** — a dark, tree-lined plaza dashboard (lime accent, glass cards) whose hero is the trail itself: four clickable stops, shade → green roof → drainage → thermal comfort, each explaining why it matters before you spend anything.
- **Honest scores** — shade reaches full marks at ~40% canopy over paths and seats; a 60 m² green-roof patch is full marks; drainage combines your poor/ok/good rating with how sealed the surface is; thermal comfort blends shade, green roof, surface heat and drainage.
- **Ranked recommendations with justifications** — each of the four categories gets an intervention (or a maintenance task when it is already in good shape), with impact, cost level (1–3), effort level (1–3) and a priority that penalises expensive works when the budget is tight.
- **Trilingual everywhere** — the web page is fully in EN/PT/ES with a visible selector, saved preference and English by default; the CLI accepts `--lang en|pt|es`; the three READMEs are equivalent.

## Real example (the built-in demo)

`./bin/ara1016 demo` uses a fixed fictional plaza — asphalt, 12% shade, no green roof, poor drainage, heat-sensitive users, medium budget — and prints (abridged):

```json
{
  "scores": {"shade": 30.0, "green_roof": 0.0, "drainage": 16.0,
             "thermal_comfort": 15.1, "overall": 16.7},
  "verdict": "Heat-stressed site: shade and surface cooling should come first.",
  "recommendations": [
    {"rank": 1, "id": "thermal_comfort", "impact": 100.0, "cost_level": 2,
     "effort_level": 1, "priority": 33.3,
     "title": "Cool the surface: lighter paving, misting points and shaded seats"},
    {"rank": 2, "id": "shade", "impact": 91.0, "cost_level": 1,
     "effort_level": 2, "priority": 30.3,
     "title": "Plant and protect shade trees along the walking trail"},
    {"rank": 3, "id": "drainage", "impact": 84.0, "cost_level": 2,
     "effort_level": 2, "priority": 21.0,
     "title": "Open permeable strips and rain gardens at the low points"},
    {"rank": 4, "id": "green_roof", "impact": 100.0, "cost_level": 3,
     "effort_level": 3, "priority": 10.4,
     "title": "Add or expand a green roof on the nearest flat roof"}
  ]
}
```

Note how the green roof has maximum impact but ranks last: it is the most expensive, hardest work, so priority divides impact by cost + effort (and a low budget penalises it further).

![ARA 1016 interface](assets/print.png)

![Demo site scores](assets/grafico.svg)

## How to run

Requires Python 3.10+ (standard library only, zero dependencies).

```bash
./bin/ara1016 demo                      # deterministic offline demo
./bin/ara1016 demo --lang pt            # ... in Portuguese (or es)
./bin/ara1016 guide exemplo/perfil.json # score your own site profile
./bin/ara1016 grafico                   # regenerate assets/grafico.svg
./bin/ara1016 serve                     # web UI on http://127.0.0.1:10160/
./bin/ara1016 --version
```

A profile is a small JSON object:

```json
{"surface": "concrete", "shade_pct": 18, "green_roof_m2": 10,
 "drainage": "ok", "heat_sensitivity": "medium", "budget_level": "low"}
```

`surface` is one of `asphalt|concrete|mixed|soil|grass`; `drainage` is `poor|ok|good`; `heat_sensitivity` and `budget_level` are `low|medium|high`.

## API (local only, 127.0.0.1:10160)

| Endpoint | Description |
|---|---|
| `GET /` | Trilingual decision-trail page (EN default, selector EN/PT/ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1016", "porta": 10160}` |
| `GET /api/demo?lang=en\|pt\|es` | The fixed fictional demo, localised |
| `POST /api/guide` | Body `{"profile": {...}, "lang": "en"}` (a flat profile also works) → scores + ranked recommendations |

## Tests

```bash
make test    # unittest: core scoring/ranking, API, page, trilingual checks
make check   # tests + grafico.svg byte-for-byte diff
make demo    # print the demo
make assets  # regenerate print.png and demo.gif (needs Pillow)
```

## Privacy

Local and private by design: the server binds only to `127.0.0.1:10160`, there are no external requests, no CDN, no telemetry and no accounts. Your site profile never leaves the machine; the demo data is fictional and fixed.

## Honest limits

This is a **planning heuristic**, not a climate model. The scores use simple, documented rules of thumb (40% canopy, 60 m² of green roof, surface heat/runoff tables) and know nothing about your city's wind, humidity, soil, tree species, building structure or regulations. **It does not replace an official agency or a professional in climate, urbanism or health** — use it to order a conversation and a first budget, then validate with the people who sign off on trees, roofs, drainage and public health in your city.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
