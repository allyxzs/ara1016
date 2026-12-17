# ARA 1016 — Guia de Clima Urbano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do ARA 1016](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo do ARA 1016">

> **Percorra a trilha de decisão — sombra, telhado verde, drenagem, conforto térmico — e saia com um plano ranqueado para a sua praça.**

O ARA 1016 é um agente local e privado que orienta decisões práticas de clima urbano para um local pequeno: uma praça, um pátio, um trecho de rua ou um pátio de escola. Você descreve o local num perfil JSON curtinho e ele pontua quatro coisas de 0 a 100 — **sombra**, **telhado verde**, **drenagem** e **conforto térmico** — e depois ranqueia intervenções concretas por **impacto, custo e esforço**, ajustando pela sensibilidade ao calor dos usuários e pelo tamanho do orçamento. Tudo roda na sua máquina, em inglês, português ou espanhol. Sem nuvem, sem conta, sem telemetria.

## O que ele faz

- **Interface da trilha de decisão** — um dashboard escuro de praça arborizada (acento lima, cartões de vidro) cujo herói é a própria trilha: quatro paradas clicáveis, sombra → telhado verde → drenagem → conforto térmico, cada uma explicando por que importa antes de você gastar qualquer coisa.
- **Pontuações honestas** — a sombra fecha a nota com ~40% de copa sobre caminhos e bancos; um trecho de 60 m² de telhado verde fecha a nota; a drenagem combina sua classificação ruim/ok/boa com o quanto a superfície é selada; o conforto térmico mistura sombra, telhado verde, calor da superfície e drenagem.
- **Recomendações ranqueadas com justificativa** — cada uma das quatro categorias recebe uma intervenção (ou uma tarefa de manutenção, quando já está bem), com impacto, nível de custo (1–3), nível de esforço (1–3) e uma prioridade que penaliza obra cara quando o orçamento é curto.
- **Trilíngue em tudo** — a página web é completa em EN/PT/ES, com seletor visível, preferência salva e inglês como padrão; a CLI aceita `--lang en|pt|es`; os três READMEs são equivalentes.

## Exemplo real (a demo embutida)

`./bin/ara1016 demo` usa uma praça fictícia fixa — asfalto, 12% de sombra, nenhum telhado verde, drenagem ruim, usuários sensíveis ao calor, orçamento médio — e imprime (resumido, aqui traduzido; a saída real segue o `--lang`):

```json
{
  "scores": {"shade": 30.0, "green_roof": 0.0, "drainage": 16.0,
             "thermal_comfort": 15.1, "overall": 16.7},
  "verdict": "Local sob estresse térmico: sombra e resfriamento da superfície vêm primeiro.",
  "recommendations": [
    {"rank": 1, "id": "thermal_comfort", "impact": 100.0, "cost_level": 2,
     "effort_level": 1, "priority": 33.3,
     "title": "Resfriar a superfície: piso claro, pontos de nebulização e bancos sombreados"},
    {"rank": 2, "id": "shade", "impact": 91.0, "cost_level": 1,
     "effort_level": 2, "priority": 30.3,
     "title": "Plantar e proteger árvores de sombra ao longo da trilha"},
    {"rank": 3, "id": "drainage", "impact": 84.0, "cost_level": 2,
     "effort_level": 2, "priority": 21.0,
     "title": "Abrir faixas permeáveis e jardins de chuva nos pontos baixos"},
    {"rank": 4, "id": "green_roof", "impact": 100.0, "cost_level": 3,
     "effort_level": 3, "priority": 10.4,
     "title": "Criar ou ampliar um telhado verde no telhado plano mais próximo"}
  ]
}
```

Repare: o telhado verde tem impacto máximo, mas fica em último — é a obra mais cara e difícil, então a prioridade divide o impacto por custo + esforço (e orçamento baixo penaliza ainda mais).

![Interface do ARA 1016](assets/print.png)

![Pontuações da praça demo](assets/grafico.svg)

## Como rodar

Requer Python 3.10+ (só biblioteca padrão, zero dependências).

```bash
./bin/ara1016 demo                      # demo offline determinística
./bin/ara1016 demo --lang pt            # ... em português (ou es)
./bin/ara1016 guide exemplo/perfil.json # pontue o perfil do seu local
./bin/ara1016 grafico                   # regenera assets/grafico.svg
./bin/ara1016 serve                     # interface web em http://127.0.0.1:10160/
./bin/ara1016 --version
```

Um perfil é um objeto JSON pequeno:

```json
{"surface": "concrete", "shade_pct": 18, "green_roof_m2": 10,
 "drainage": "ok", "heat_sensitivity": "medium", "budget_level": "low"}
```

`surface` é um de `asphalt|concrete|mixed|soil|grass`; `drainage` é `poor|ok|good`; `heat_sensitivity` e `budget_level` são `low|medium|high`.

## API (só local, 127.0.0.1:10160)

| Endpoint | Descrição |
|---|---|
| `GET /` | Página trilíngue da trilha de decisão (inglês padrão, seletor EN/PT/ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1016", "porta": 10160}` |
| `GET /api/demo?lang=en\|pt\|es` | A demo fictícia fixa, localizada |
| `POST /api/guide` | Corpo `{"profile": {...}, "lang": "pt"}` (perfil direto também funciona) → pontuações + recomendações ranqueadas |

## Testes

```bash
make test    # unittest: núcleo, API, página e checagens trilíngues
make check   # testes + diff byte a byte do grafico.svg
make demo    # imprime a demo
make assets  # regenera print.png e demo.gif (requer Pillow)
```

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:10160`, não há requisições externas, CDN, telemetria nem contas. O perfil do seu local nunca sai da máquina; os dados da demo são fictícios e fixos.

## Limites honestos

Isto é uma **heurística de planejamento**, não um modelo climático. As pontuações usam regras de bolso simples e documentadas (40% de copa, 60 m² de telhado verde, tabelas de calor/escoamento por superfície) e não sabem nada sobre vento, umidade, solo, espécies de árvores, estrutura dos prédios ou normas da sua cidade. **Não substitui órgão oficial nem profissional de clima, urbanismo ou saúde** — use para ordenar uma conversa e um primeiro orçamento, e depois valide com quem assina árvores, telhados, drenagem e saúde pública na sua cidade.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
