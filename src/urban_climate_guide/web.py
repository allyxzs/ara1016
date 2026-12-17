"""Trilingual web page for ARA 1016 (EN default, PT, ES). No external assets."""

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1016 — Urban Climate Guide</title>
<style>
  * { box-sizing: border-box; }
  body { margin:0; font-family: system-ui, "Segoe UI", Roboto, sans-serif; color:#e9f7df;
    background:
      radial-gradient(560px 300px at 12% -60px, rgba(163,230,53,.20), transparent 65%),
      radial-gradient(520px 280px at 88% -40px, rgba(74,222,128,.14), transparent 65%),
      linear-gradient(180deg,#0a140e 0%,#0b1a11 55%,#081009 100%);
    min-height:100vh; }
  .canopy { display:flex; justify-content:space-between; padding:0 4vw; pointer-events:none; }
  .canopy i { width:110px; height:110px; border-radius:50%; margin-top:-58px;
    background:radial-gradient(circle at 38% 34%, #3f6212, #16281a 72%);
    box-shadow: inset 0 0 0 2px rgba(163,230,53,.18); }
  .wrap { max-width:1060px; margin:0 auto; padding:10px 18px 44px; }
  header { display:flex; flex-wrap:wrap; gap:14px; align-items:flex-start; justify-content:space-between; }
  .badge { display:inline-block; padding:4px 12px; border-radius:999px; font-size:12px; letter-spacing:.14em;
    color:#0b1510; background:#a3e635; font-weight:800; }
  h1 { margin:10px 0 4px; font-size:clamp(28px,5vw,44px); line-height:1.05; }
  .sub { margin:0; color:#b9d6a4; max-width:620px; }
  .langs { display:flex; gap:6px; flex-wrap:wrap; }
  .langs button { cursor:pointer; border:1px solid rgba(163,230,53,.45); background:rgba(20,36,24,.72);
    color:#d9f99d; border-radius:999px; padding:7px 16px; font-weight:700; }
  .langs button[aria-pressed="true"] { background:#a3e635; color:#0b1510; }
  .glass { background:rgba(18,34,22,.66); border:1px solid rgba(163,230,53,.22); border-radius:22px;
    backdrop-filter: blur(10px); box-shadow:0 18px 40px rgba(0,0,0,.35); padding:20px; margin-top:18px; }
  h2 { margin:0 0 14px; font-size:19px; }
  .trail { position:relative; display:flex; flex-wrap:wrap; gap:12px; justify-content:space-between; }
  .trail::before { content:""; position:absolute; left:6%; right:6%; top:34px; border-top:3px dashed rgba(163,230,53,.5); }
  .node { position:relative; z-index:1; flex:1 1 150px; max-width:230px; cursor:pointer; text-align:center;
    background:rgba(11,24,15,.9); color:#e9f7df; border:1px solid rgba(163,230,53,.3); border-radius:18px; padding:14px 10px; }
  .node .dot { width:42px; height:42px; margin:0 auto 8px; border-radius:50%; display:grid; place-items:center;
    background:radial-gradient(circle at 36% 32%, #d9f99d, #65a30d); color:#0b1510; font-weight:900; font-size:18px; }
  .node.active { border-color:#a3e635; box-shadow:0 0 0 2px rgba(163,230,53,.45), 0 10px 26px rgba(0,0,0,.4); }
  .node small { display:block; color:#a9c98f; margin-top:3px; }
  #nodeDetail { margin:14px 2px 0; color:#d3ecbb; min-height:24px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr)); gap:14px; }
  label { display:block; font-size:13px; color:#b9d6a4; margin-bottom:6px; }
  select, input { width:100%; padding:11px 12px; border-radius:12px; border:1px solid rgba(163,230,53,.35);
    background:#0d1d12; color:#e9f7df; font-size:15px; }
  .run { margin-top:16px; cursor:pointer; border:0; border-radius:999px; padding:13px 28px; font-size:16px;
    font-weight:800; color:#0b1510; background:linear-gradient(90deg,#a3e635,#4ade80); }
  .hint { color:#93b57c; font-size:13px; margin-left:10px; }
  .scores { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr)); gap:12px; }
  .score { background:rgba(11,24,15,.85); border:1px solid rgba(163,230,53,.25); border-radius:18px; padding:14px; }
  .score b { font-size:40px; line-height:1; color:#d9f99d; }
  .score span { display:block; color:#a9c98f; font-size:13px; margin-top:5px; }
  .bar { height:8px; border-radius:99px; background:#1d2f22; margin-top:10px; overflow:hidden; }
  .bar i { display:block; height:100%; background:linear-gradient(90deg,#65a30d,#a3e635); }
  .rec { display:flex; gap:14px; flex-wrap:wrap; padding:15px 0; border-top:1px solid rgba(163,230,53,.16); }
  .rank { width:40px; height:40px; flex:0 0 40px; border-radius:50%; display:grid; place-items:center;
    background:#a3e635; color:#0b1510; font-weight:900; font-size:18px; }
  .rec div { flex:1 1 260px; min-width:0; }
  .rec h3 { margin:2px 0 5px; font-size:16px; }
  .rec p { margin:0; color:#c4e2ab; }
  .pills { display:flex; gap:6px; flex-wrap:wrap; margin-top:8px; }
  .pill { font-size:12px; padding:3px 10px; border-radius:999px; border:1px solid rgba(163,230,53,.4); color:#d9f99d; }
  #verdict { font-size:18px; font-weight:700; color:#d9f99d; }
  #error { color:#fca5a5; font-weight:700; }
  footer { color:#7fa068; font-size:13px; margin-top:22px; }
</style>
</head>
<body>
<div class="canopy" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<div class="wrap">
  <header>
    <div>
      <span class="badge">ARA 1016 · 127.0.0.1:10160</span>
      <h1 data-i18n="title"></h1>
      <p class="sub" data-i18n="subtitle"></p>
    </div>
    <nav class="langs" aria-label="Language">
      <button type="button" data-lang="en">EN</button>
      <button type="button" data-lang="pt">PT</button>
      <button type="button" data-lang="es">ES</button>
    </nav>
  </header>

  <section class="glass">
    <h2 data-i18n="trail_title"></h2>
    <div class="trail" id="trail">
      <button type="button" class="node active" data-node="shade"><span class="dot">1</span><strong data-i18n="node_shade"></strong><small data-i18n="node_shade_hint"></small></button>
      <button type="button" class="node" data-node="green"><span class="dot">2</span><strong data-i18n="node_green"></strong><small data-i18n="node_green_hint"></small></button>
      <button type="button" class="node" data-node="drainage"><span class="dot">3</span><strong data-i18n="node_drainage"></strong><small data-i18n="node_drainage_hint"></small></button>
      <button type="button" class="node" data-node="thermal"><span class="dot">4</span><strong data-i18n="node_thermal"></strong><small data-i18n="node_thermal_hint"></small></button>
    </div>
    <p id="nodeDetail"></p>
  </section>

  <section class="glass">
    <h2 data-i18n="form_title"></h2>
    <div class="grid">
      <div><label for="surface" data-i18n="f_surface"></label>
        <select id="surface">
          <option value="asphalt" data-i18n="opt_asphalt"></option>
          <option value="concrete" data-i18n="opt_concrete"></option>
          <option value="mixed" data-i18n="opt_mixed"></option>
          <option value="soil" data-i18n="opt_soil"></option>
          <option value="grass" data-i18n="opt_grass"></option>
        </select></div>
      <div><label for="shade" data-i18n="f_shade"></label>
        <input id="shade" type="number" min="0" max="100" step="1" value="12"></div>
      <div><label for="roof" data-i18n="f_roof"></label>
        <input id="roof" type="number" min="0" step="1" value="0"></div>
      <div><label for="drainage" data-i18n="f_drainage"></label>
        <select id="drainage">
          <option value="poor" data-i18n="opt_poor"></option>
          <option value="ok" data-i18n="opt_ok"></option>
          <option value="good" data-i18n="opt_good"></option>
        </select></div>
      <div><label for="sensitivity" data-i18n="f_sens"></label>
        <select id="sensitivity">
          <option value="low" data-i18n="opt_low"></option>
          <option value="medium" data-i18n="opt_medium"></option>
          <option value="high" selected data-i18n="opt_high"></option>
        </select></div>
      <div><label for="budget" data-i18n="f_budget"></label>
        <select id="budget">
          <option value="low" data-i18n="opt_low"></option>
          <option value="medium" selected data-i18n="opt_medium"></option>
          <option value="high" data-i18n="opt_high"></option>
        </select></div>
    </div>
    <button class="run" id="run" type="button" data-i18n="run"></button>
    <span class="hint" data-i18n="demo_hint"></span>
    <p id="error" role="alert"></p>
  </section>

  <section class="glass" id="results" hidden>
    <h2 data-i18n="results_title"></h2>
    <p id="verdict"></p>
    <div class="scores" id="scores"></div>
    <div id="recs"></div>
  </section>

  <footer data-i18n="footer_note"></footer>
</div>
<script>
const I18N = {
  en: {
    title: "Urban Climate Guide",
    subtitle: "Walk the decision trail of a tree-lined plaza: shade, green roof, drainage and thermal comfort, ranked for your site and budget.",
    trail_title: "The decision trail",
    node_shade: "Shade", node_shade_hint: "canopy over paths",
    node_shade_desc: "Shade first: canopy over paths and seats is the cheapest cooling a plaza can buy — aim for about 40% cover.",
    node_green: "Green roof", node_green_hint: "cool roofs nearby",
    node_green_desc: "Green roofs cool the rooms below and hold rainwater on the block instead of sending it to the street.",
    node_drainage: "Drainage", node_drainage_hint: "rain where it falls",
    node_drainage_desc: "Permeable strips and rain gardens let storm water soak in at the low points instead of flooding the trail.",
    node_thermal: "Thermal comfort", node_thermal_hint: "how it feels to stay",
    node_thermal_desc: "Thermal comfort is the sum of the trail: surface, shade, roof and water decide whether people linger or hurry through.",
    form_title: "Describe your site",
    f_surface: "Main surface", f_shade: "Shade cover (%)", f_roof: "Green roof (m²)",
    f_drainage: "Drainage today", f_sens: "Heat sensitivity of users", f_budget: "Budget level",
    opt_asphalt: "Asphalt", opt_concrete: "Concrete", opt_mixed: "Mixed paving",
    opt_soil: "Bare soil", opt_grass: "Grass / planted",
    opt_poor: "Poor — puddles and runoff", opt_ok: "OK — drains slowly", opt_good: "Good — soaks in",
    opt_low: "Low", opt_medium: "Medium", opt_high: "High",
    run: "Rank my interventions", running: "Walking the trail…",
    demo_hint: "Pre-filled with the fictional demo plaza; edit freely.",
    results_title: "Scores and ranked recommendations",
    overall: "Overall", score_shade: "Shade", score_green_roof: "Green roof",
    score_drainage: "Drainage", score_thermal_comfort: "Thermal comfort",
    impact: "Impact", cost: "Cost", effort: "Effort", priority: "Priority",
    error: "Could not reach the local agent. Is it running on 127.0.0.1:10160?",
    footer_note: "Local and private: nothing leaves this machine. Planning heuristic only — not a substitute for an official agency or a professional in climate, urbanism or health."
  },
  pt: {
    title: "Guia de Clima Urbano",
    subtitle: "Percorra a trilha de decisão de uma praça arborizada: sombra, telhado verde, drenagem e conforto térmico, ranqueados para o seu local e orçamento.",
    trail_title: "A trilha de decisão",
    node_shade: "Sombra", node_shade_hint: "copa sobre os caminhos",
    node_shade_desc: "Sombra primeiro: copa sobre caminhos e bancos é o resfriamento mais barato de uma praça — mire cerca de 40% de cobertura.",
    node_green: "Telhado verde", node_green_hint: "telhados frescos por perto",
    node_green_desc: "Telhados verdes resfriam os ambientes abaixo e seguram a água da chuva no quarteirão, em vez de mandá-la para a rua.",
    node_drainage: "Drenagem", node_drainage_hint: "chuva onde ela cai",
    node_drainage_desc: "Faixas permeáveis e jardins de chuva fazem a água infiltrar nos pontos baixos, em vez de alagar a trilha.",
    node_thermal: "Conforto térmico", node_thermal_hint: "como é ficar no local",
    node_thermal_desc: "O conforto térmico é a soma da trilha: superfície, sombra, telhado e água decidem se as pessoas ficam ou só atravessam correndo.",
    form_title: "Descreva o seu local",
    f_surface: "Superfície principal", f_shade: "Cobertura de sombra (%)", f_roof: "Telhado verde (m²)",
    f_drainage: "Drenagem hoje", f_sens: "Sensibilidade ao calor dos usuários", f_budget: "Nível de orçamento",
    opt_asphalt: "Asfalto", opt_concrete: "Concreto", opt_mixed: "Piso misto",
    opt_soil: "Terra nua", opt_grass: "Grama / plantio",
    opt_poor: "Ruim — poças e escoamento", opt_ok: "Ok — drena devagar", opt_good: "Boa — infiltra",
    opt_low: "Baixo", opt_medium: "Médio", opt_high: "Alto",
    run: "Ranquear minhas intervenções", running: "Percorrendo a trilha…",
    demo_hint: "Pré-preenchido com a praça fictícia da demo; edite à vontade.",
    results_title: "Pontuações e recomendações ranqueadas",
    overall: "Geral", score_shade: "Sombra", score_green_roof: "Telhado verde",
    score_drainage: "Drenagem", score_thermal_comfort: "Conforto térmico",
    impact: "Impacto", cost: "Custo", effort: "Esforço", priority: "Prioridade",
    error: "Não consegui falar com o agente local. Ele está rodando em 127.0.0.1:10160?",
    footer_note: "Local e privado: nada sai desta máquina. Heurística de planejamento — não substitui órgão oficial nem profissional de clima, urbanismo ou saúde."
  },
  es: {
    title: "Guía de Clima Urbano",
    subtitle: "Recorra el sendero de decisión de una plaza arbolada: sombra, techo verde, drenaje y confort térmico, clasificados para su lugar y presupuesto.",
    trail_title: "El sendero de decisión",
    node_shade: "Sombra", node_shade_hint: "copa sobre los caminos",
    node_shade_desc: "La sombra primero: la copa sobre caminos y bancos es el enfriamiento más barato de una plaza — apunte a cerca del 40% de cobertura.",
    node_green: "Techo verde", node_green_hint: "techos frescos cercanos",
    node_green_desc: "Los techos verdes enfrían los ambientes de abajo y retienen el agua de lluvia en la manzana, en vez de enviarla a la calle.",
    node_drainage: "Drenaje", node_drainage_hint: "lluvia donde cae",
    node_drainage_desc: "Las franjas permeables y los jardines de lluvia hacen que el agua se infiltre en los puntos bajos, en vez de inundar el sendero.",
    node_thermal: "Confort térmico", node_thermal_hint: "cómo se siente quedarse",
    node_thermal_desc: "El confort térmico es la suma del sendero: superficie, sombra, techo y agua deciden si la gente se queda o solo cruza apurada.",
    form_title: "Describa su lugar",
    f_surface: "Superficie principal", f_shade: "Cobertura de sombra (%)", f_roof: "Techo verde (m²)",
    f_drainage: "Drenaje hoy", f_sens: "Sensibilidad al calor de los usuarios", f_budget: "Nivel de presupuesto",
    opt_asphalt: "Asfalto", opt_concrete: "Concreto", opt_mixed: "Pavimento mixto",
    opt_soil: "Tierra desnuda", opt_grass: "Césped / plantación",
    opt_poor: "Malo — charcos y escorrentía", opt_ok: "Ok — drena despacio", opt_good: "Bueno — se infiltra",
    opt_low: "Bajo", opt_medium: "Medio", opt_high: "Alto",
    run: "Clasificar mis intervenciones", running: "Recorriendo el sendero…",
    demo_hint: "Prellenado con la plaza ficticia de la demo; edite libremente.",
    results_title: "Puntuaciones y recomendaciones clasificadas",
    overall: "General", score_shade: "Sombra", score_green_roof: "Techo verde",
    score_drainage: "Drenaje", score_thermal_comfort: "Confort térmico",
    impact: "Impacto", cost: "Costo", effort: "Esfuerzo", priority: "Prioridad",
    error: "No pude hablar con el agente local. ¿Está corriendo en 127.0.0.1:10160?",
    footer_note: "Local y privado: nada sale de esta máquina. Heurística de planificación — no sustituye a un organismo oficial ni a un profesional del clima, el urbanismo o la salud."
  }
};
const HTML_LANG = { en: "en", pt: "pt-BR", es: "es" };
let lang = localStorage.getItem("ara1016-lang") || "en";
if (!I18N[lang]) lang = "en";
let activeNode = "shade";
let lastResult = null;
const t = (k) => I18N[lang][k] || k;
const esc = (s) => String(s).replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function applyLang(next) {
  lang = next;
  localStorage.setItem("ara1016-lang", lang);
  document.documentElement.lang = HTML_LANG[lang];
  document.title = "ARA 1016 — " + t("title");
  document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll(".langs button").forEach((b) =>
    b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
  document.getElementById("nodeDetail").textContent = t("node_" + activeNode + "_desc");
  if (lastResult) render(lastResult, true);
}

function render(data, keep) {
  lastResult = data;
  const box = document.getElementById("results");
  box.hidden = false;
  document.getElementById("verdict").textContent = data.verdict;
  const order = ["overall", "shade", "green_roof", "drainage", "thermal_comfort"];
  document.getElementById("scores").innerHTML = order.map((k) =>
    `<div class="score"><b>${esc(data.scores[k])}</b><span>${esc(k === "overall" ? t("overall") : t("score_" + k))}</span>` +
    `<div class="bar"><i style="width:${Math.max(0, Math.min(100, data.scores[k]))}%"></i></div></div>`).join("");
  document.getElementById("recs").innerHTML = data.recommendations.map((r) =>
    `<div class="rec"><span class="rank">${esc(r.rank)}</span><div><h3>${esc(r.title)}</h3>` +
    `<p>${esc(r.justification)}</p><div class="pills">` +
    `<span class="pill">${esc(r.category)}</span>` +
    `<span class="pill">${esc(t("impact"))} ${esc(r.impact)}</span>` +
    `<span class="pill">${esc(t("cost"))} ${esc(r.cost_level)}/3</span>` +
    `<span class="pill">${esc(t("effort"))} ${esc(r.effort_level)}/3</span>` +
    `<span class="pill">${esc(t("priority"))} ${esc(r.priority)}</span>` +
    `</div></div></div>`).join("");
  if (!keep) box.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function runGuide() {
  const btn = document.getElementById("run");
  const err = document.getElementById("error");
  err.textContent = "";
  btn.textContent = t("running");
  const profile = {
    surface: document.getElementById("surface").value,
    shade_pct: Number(document.getElementById("shade").value),
    green_roof_m2: Number(document.getElementById("roof").value),
    drainage: document.getElementById("drainage").value,
    heat_sensitivity: document.getElementById("sensitivity").value,
    budget_level: document.getElementById("budget").value
  };
  try {
    const resp = await fetch("/api/guide", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ profile: profile, lang: lang })
    });
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.error || resp.status);
    render(data, false);
  } catch (e) {
    err.textContent = t("error");
  } finally {
    btn.textContent = t("run");
  }
}

document.querySelectorAll(".langs button").forEach((b) =>
  b.addEventListener("click", () => { applyLang(b.dataset.lang); if (lastResult) runGuide(); }));
document.querySelectorAll(".node").forEach((n) =>
  n.addEventListener("click", () => {
    activeNode = n.dataset.node;
    document.querySelectorAll(".node").forEach((x) => x.classList.toggle("active", x === n));
    document.getElementById("nodeDetail").textContent = t("node_" + activeNode + "_desc");
  }));
document.getElementById("run").addEventListener("click", runGuide);
applyLang(lang);
runGuide();
</script>
</body>
</html>
"""
