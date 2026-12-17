"""ARA 1016 — Urban Climate Guide / Guia de Clima Urbano.

Local, private, deterministic decision support for a small urban site
(plaza, courtyard, street segment, schoolyard). Given a simple profile it
scores shade, green roof, drainage and thermal comfort, then ranks
practical interventions by impact, cost and effort.

It is a planning heuristic, not a climate model: it does not replace an
official agency or a professional in climate, urbanism or health.
"""
from __future__ import annotations

VERSAO = "1.0.0"
AGENTE = "ara1016"
PORTA = 10160
LANGS = ("en", "pt", "es")

SURFACES = ("asphalt", "concrete", "mixed", "soil", "grass")
DRAINAGE = ("poor", "ok", "good")
LEVELS = ("low", "medium", "high")

# How much each surface heats up / sheds water (0 = cool & permeable).
_SURFACE_HEAT = {"asphalt": 95, "concrete": 80, "mixed": 55, "soil": 35, "grass": 20}
_SURFACE_RUNOFF = {"asphalt": 95, "concrete": 85, "mixed": 55, "soil": 35, "grass": 20}
_DRAINAGE_BASE = {"poor": 25, "ok": 60, "good": 90}
_SENSITIVITY = {"low": 0.8, "medium": 1.0, "high": 1.3}
_BUDGET = {"low": 1, "medium": 2, "high": 3}

TEXTS = {
    "en": {
        "cat_shade": "Shade", "cat_green_roof": "Green roof",
        "cat_drainage": "Drainage", "cat_thermal_comfort": "Thermal comfort",
        "rec_shade_title": "Plant and protect shade trees along the walking trail",
        "rec_shade_why": "Shade is at {shade_pct}% (target ~40% canopy over paths and seats); tree shade is the cheapest degree of cooling a plaza can buy.",
        "rec_shade_maintain": "Maintain the existing canopy and replace any tree that dies",
        "rec_shade_maintain_why": "Shade already reaches {shade_pct}%; the job now is pruning, watering young trees and keeping the canopy continuous.",
        "rec_green_roof_title": "Add or expand a green roof on the nearest flat roof",
        "rec_green_roof_why": "Only {green_roof_m2} m² of green roof today; each added patch cools the rooms below and slows rainwater leaving the block.",
        "rec_green_roof_maintain": "Keep the green roof irrigated and inspect its membrane yearly",
        "rec_green_roof_maintain_why": "{green_roof_m2} m² of green roof is already a solid patch; maintenance protects the cooling and retention it delivers.",
        "rec_drainage_title": "Open permeable strips and rain gardens at the low points",
        "rec_drainage_why": "Drainage is rated '{drainage}' on a mostly sealed surface, so storm water runs off instead of soaking in where it falls.",
        "rec_drainage_maintain": "Clear inlets before the rainy season and keep permeable areas unsealed",
        "rec_drainage_maintain_why": "Drainage is rated '{drainage}'; routine clearing keeps that performance instead of buying new works.",
        "rec_thermal_comfort_title": "Cool the surface: lighter paving, misting points and shaded seats",
        "rec_thermal_comfort_why": "The {surface} surface stores heat all day; lighter, permeable paving plus shaded rest points cut the felt temperature where people actually stay.",
        "rec_thermal_comfort_maintain": "Keep rest points shaded and monitor comfort on the hottest afternoons",
        "rec_thermal_comfort_maintain_why": "Thermal comfort is already reasonable for a {surface} surface; watch the hottest hours before spending on new works.",
        "verdict_hot": "Heat-stressed site: shade and surface cooling should come first.",
        "verdict_mixed": "Mixed site: a few targeted interventions will move comfort a lot.",
        "verdict_good": "Comfortable site: maintain what works and fill the remaining gaps.",
        "note": "Planning heuristic only — not a substitute for an official agency or a professional in climate, urbanism or health.",
    },
    "pt": {
        "cat_shade": "Sombra", "cat_green_roof": "Telhado verde",
        "cat_drainage": "Drenagem", "cat_thermal_comfort": "Conforto térmico",
        "rec_shade_title": "Plantar e proteger árvores de sombra ao longo da trilha",
        "rec_shade_why": "A sombra está em {shade_pct}% (meta ~40% de copa sobre caminhos e bancos); sombra de árvore é o grau de resfriamento mais barato de uma praça.",
        "rec_shade_maintain": "Manter a copa existente e repor qualquer árvore que morra",
        "rec_shade_maintain_why": "A sombra já chega a {shade_pct}%; agora o trabalho é podar, regar as árvores jovens e manter a copa contínua.",
        "rec_green_roof_title": "Criar ou ampliar um telhado verde no telhado plano mais próximo",
        "rec_green_roof_why": "Hoje são só {green_roof_m2} m² de telhado verde; cada trecho a mais resfria os ambientes abaixo e segura a água da chuva no quarteirão.",
        "rec_green_roof_maintain": "Manter o telhado verde irrigado e inspecionar a manta todo ano",
        "rec_green_roof_maintain_why": "{green_roof_m2} m² de telhado verde já é um trecho sólido; a manutenção protege o resfriamento e a retenção que ele entrega.",
        "rec_drainage_title": "Abrir faixas permeáveis e jardins de chuva nos pontos baixos",
        "rec_drainage_why": "A drenagem está classificada como '{drainage}' sobre uma superfície quase toda selada, então a água da chuva escorre em vez de infiltrar onde cai.",
        "rec_drainage_maintain": "Limpar as bocas de lobo antes das chuvas e não selar as áreas permeáveis",
        "rec_drainage_maintain_why": "A drenagem está classificada como '{drainage}'; a limpeza de rotina mantém esse desempenho sem obra nova.",
        "rec_thermal_comfort_title": "Resfriar a superfície: piso claro, pontos de nebulização e bancos sombreados",
        "rec_thermal_comfort_why": "A superfície de {surface} guarda calor o dia todo; piso claro e permeável com pontos de descanso sombreados corta a sensação térmica onde as pessoas ficam.",
        "rec_thermal_comfort_maintain": "Manter os pontos de descanso sombreados e observar o conforto nas tardes mais quentes",
        "rec_thermal_comfort_maintain_why": "O conforto térmico já é razoável para uma superfície de {surface}; observe os horários mais quentes antes de gastar com obra nova.",
        "verdict_hot": "Local sob estresse térmico: sombra e resfriamento da superfície vêm primeiro.",
        "verdict_mixed": "Local misto: poucas intervenções certeiras mudam muito o conforto.",
        "verdict_good": "Local confortável: mantenha o que funciona e feche as lacunas restantes.",
        "note": "Heurística de planejamento — não substitui órgão oficial nem profissional de clima, urbanismo ou saúde.",
    },
    "es": {
        "cat_shade": "Sombra", "cat_green_roof": "Techo verde",
        "cat_drainage": "Drenaje", "cat_thermal_comfort": "Confort térmico",
        "rec_shade_title": "Plantar y proteger árboles de sombra a lo largo del sendero",
        "rec_shade_why": "La sombra está en {shade_pct}% (meta ~40% de copa sobre caminos y bancos); la sombra de un árbol es el grado de enfriamiento más barato de una plaza.",
        "rec_shade_maintain": "Mantener la copa existente y reponer cualquier árbol que muera",
        "rec_shade_maintain_why": "La sombra ya llega a {shade_pct}%; ahora toca podar, regar los árboles jóvenes y mantener la copa continua.",
        "rec_green_roof_title": "Crear o ampliar un techo verde en el techo plano más cercano",
        "rec_green_roof_why": "Hoy hay solo {green_roof_m2} m² de techo verde; cada tramo más enfría los ambientes de abajo y retiene el agua de lluvia en la manzana.",
        "rec_green_roof_maintain": "Mantener el techo verde regado e inspeccionar su membrana cada año",
        "rec_green_roof_maintain_why": "{green_roof_m2} m² de techo verde ya es un tramo sólido; el mantenimiento protege el enfriamiento y la retención que aporta.",
        "rec_drainage_title": "Abrir franjas permeables y jardines de lluvia en los puntos bajos",
        "rec_drainage_why": "El drenaje está clasificado como '{drainage}' sobre una superficie casi toda sellada, así que el agua de lluvia escurre en vez de infiltrarse donde cae.",
        "rec_drainage_maintain": "Limpiar las bocas de tormenta antes de las lluvias y no sellar las áreas permeables",
        "rec_drainage_maintain_why": "El drenaje está clasificado como '{drainage}'; la limpieza de rutina mantiene ese desempeño sin obra nueva.",
        "rec_thermal_comfort_title": "Enfriar la superficie: pavimento claro, puntos de nebulización y bancos con sombra",
        "rec_thermal_comfort_why": "La superficie de {surface} guarda calor todo el día; pavimento claro y permeable con puntos de descanso sombreados baja la sensación térmica donde la gente se queda.",
        "rec_thermal_comfort_maintain": "Mantener los puntos de descanso sombreados y observar el confort en las tardes más calurosas",
        "rec_thermal_comfort_maintain_why": "El confort térmico ya es razonable para una superficie de {surface}; observe las horas más calurosas antes de gastar en obra nueva.",
        "verdict_hot": "Lugar bajo estrés térmico: la sombra y el enfriamiento de la superficie van primero.",
        "verdict_mixed": "Lugar mixto: pocas intervenciones certeras cambian mucho el confort.",
        "verdict_good": "Lugar confortable: mantenga lo que funciona y cierre las brechas restantes.",
        "note": "Heurística de planificación — no sustituye a un organismo oficial ni a un profesional del clima, el urbanismo o la salud.",
    },
}

# (category, cost 1-3, effort 1-3) for a fresh intervention in that category.
_CANDIDATES = {
    "shade": (1, 2),
    "green_roof": (3, 3),
    "drainage": (2, 2),
    "thermal_comfort": (2, 1),
}


def _clamp(v, lo=0.0, hi=100.0):
    return max(lo, min(hi, v))


def _round1(v):
    return round(float(v), 1)


def validate(profile):
    if not isinstance(profile, dict):
        raise ValueError("profile must be a JSON object")
    p = dict(profile)
    surface = str(p.get("surface", "")).strip().lower()
    if surface not in SURFACES:
        raise ValueError(f"surface must be one of {', '.join(SURFACES)}")
    drainage = str(p.get("drainage", "")).strip().lower()
    if drainage not in DRAINAGE:
        raise ValueError(f"drainage must be one of {', '.join(DRAINAGE)}")
    for field in ("heat_sensitivity", "budget_level"):
        val = str(p.get(field, "")).strip().lower()
        if val not in LEVELS:
            raise ValueError(f"{field} must be one of {', '.join(LEVELS)}")
        p[field] = val
    try:
        shade = float(p.get("shade_pct"))
        roof = float(p.get("green_roof_m2"))
    except (TypeError, ValueError):
        raise ValueError("shade_pct and green_roof_m2 must be numbers") from None
    if not 0 <= shade <= 100:
        raise ValueError("shade_pct must be between 0 and 100")
    if not 0 <= roof <= 100000:
        raise ValueError("green_roof_m2 must be between 0 and 100000")
    p.update(surface=surface, drainage=drainage,
             shade_pct=_round1(shade), green_roof_m2=_round1(roof))
    return p


def scores(profile):
    """0–100 scores per category (100 = comfortable / well covered)."""
    p = validate(profile)
    shade = _clamp(p["shade_pct"] / 40.0 * 100)          # 40% canopy = full marks
    green = _clamp(p["green_roof_m2"] / 60.0 * 100)      # 60 m² patch = full marks
    runoff_penalty = (_SURFACE_RUNOFF[p["surface"]] - 50) / 5.0
    drainage = _clamp(_DRAINAGE_BASE[p["drainage"]] - runoff_penalty)
    surface_cool = 100 - _SURFACE_HEAT[p["surface"]]
    thermal = _clamp(0.40 * shade + 0.20 * green + 0.30 * surface_cool
                     + 0.10 * drainage)
    overall = _clamp(0.30 * shade + 0.20 * green + 0.20 * drainage + 0.30 * thermal)
    return {
        "shade": _round1(shade),
        "green_roof": _round1(green),
        "drainage": _round1(drainage),
        "thermal_comfort": _round1(thermal),
        "overall": _round1(overall),
    }


def guide(profile, lang="en"):
    """Scores + ranked recommendations for one site profile."""
    if lang not in LANGS:
        raise ValueError(f"lang must be one of {', '.join(LANGS)}")
    p = validate(profile)
    t = TEXTS[lang]
    sc = scores(p)
    sens = _SENSITIVITY[p["heat_sensitivity"]]
    budget = _BUDGET[p["budget_level"]]
    fmt = {"shade_pct": f"{p['shade_pct']:g}", "green_roof_m2": f"{p['green_roof_m2']:g}",
           "drainage": p["drainage"], "surface": p["surface"]}

    recs = []
    for cat, (cost, effort) in _CANDIDATES.items():
        gap = 100 - sc[cat]
        maintain = gap <= 15
        if maintain:
            cost, effort = 1, 1
        # Impact: closing the gap, amplified when people are heat-sensitive
        # (thermal/shade matter most) and when drainage is the weak point.
        weight = sens if cat in ("shade", "thermal_comfort") else 1.0
        impact = _clamp(gap * weight)
        # Priority: impact per unit of cost+effort; a tight budget penalises
        # expensive works extra, a generous one barely does.
        budget_penalty = 1 + max(0, cost - budget) * 0.6
        priority = _round1(impact / (cost + effort) / budget_penalty)
        title_key = f"rec_{cat}_maintain" if maintain else f"rec_{cat}_title"
        why_key = f"rec_{cat}_maintain_why" if maintain else f"rec_{cat}_why"
        recs.append({
            "id": cat,
            "category": t[f"cat_{cat}"],
            "title": t[title_key],
            "justification": t[why_key].format(**fmt),
            "score_now": sc[cat],
            "impact": _round1(impact),
            "cost_level": cost,
            "effort_level": effort,
            "priority": priority,
            "kind": "maintain" if maintain else "intervene",
        })
    recs.sort(key=lambda r: (-r["priority"], -r["impact"], r["id"]))
    for i, r in enumerate(recs, 1):
        r["rank"] = i

    overall = sc["overall"]
    verdict = t["verdict_hot"] if overall < 40 else (
        t["verdict_mixed"] if overall < 70 else t["verdict_good"])
    return {
        "agente": AGENTE,
        "lang": lang,
        "profile": p,
        "scores": sc,
        "verdict": verdict,
        "recommendations": recs,
        "note": t["note"],
    }


DEMO_PROFILE = {
    "surface": "asphalt",
    "shade_pct": 12,
    "green_roof_m2": 0,
    "drainage": "poor",
    "heat_sensitivity": "high",
    "budget_level": "medium",
}


def demo(lang="en"):
    """Deterministic offline demo with fixed fictional data."""
    result = guide(DEMO_PROFILE, lang=lang)
    result["demo"] = True
    result["reference"] = "fixed fictional plaza profile (offline demo)"
    return result


def grafico_svg(lang="en"):
    """Deterministic SVG bar chart of the demo scores (lime on dark plaza)."""
    if lang not in LANGS:
        raise ValueError(f"lang must be one of {', '.join(LANGS)}")
    t = TEXTS[lang]
    sc = demo(lang)["scores"]
    rows = [("shade", sc["shade"]), ("green_roof", sc["green_roof"]),
            ("drainage", sc["drainage"]), ("thermal_comfort", sc["thermal_comfort"]),
            ("overall", sc["overall"])]
    labels = {"overall": {"en": "Overall", "pt": "Geral", "es": "General"}[lang]}
    title = {"en": "ARA 1016 — demo site scores", "pt": "ARA 1016 — pontuações da praça demo",
             "es": "ARA 1016 — puntuaciones de la plaza demo"}[lang]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="360" '
        'viewBox="0 0 720 360" role="img">',
        '<rect width="720" height="360" rx="24" fill="#0b1510"/>',
        f'<text x="36" y="48" font-family="sans-serif" font-size="22" '
        f'font-weight="700" fill="#e9f7df">{title}</text>',
    ]
    for i, (cat, value) in enumerate(rows):
        y = 84 + i * 52
        label = labels[cat] if cat in labels else t[f"cat_{cat}"]
        width = round(value * 3.6, 1)
        color = "#a3e635" if cat != "overall" else "#d9f99d"
        parts.append(
            f'<text x="36" y="{y + 16}" font-family="sans-serif" font-size="15" '
            f'fill="#cfe8bd">{label}</text>')
        parts.append(f'<rect x="220" y="{y}" width="360" height="20" rx="10" fill="#1d2f22"/>')
        parts.append(f'<rect x="220" y="{y}" width="{width}" height="20" rx="10" fill="{color}"/>')
        parts.append(
            f'<text x="596" y="{y + 16}" font-family="sans-serif" font-size="16" '
            f'font-weight="700" fill="#e9f7df">{value:g}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
