# Feature 02 — Canais da Fase 1: Streamlit e CLI (ports & adapters)

**Status:** ✅ entregue · **Commits:** `ae1cd21` (adapters + renderers), `f2a9cf0` (currículo de exemplo)

## O que é

Os dois primeiros canais do produto — a interface web (Streamlit) e a CLI — construídos
sobre a arquitetura **ports & adapters** que torna cada canal novo um módulo isolado,
sem tocar o core. A CLI existe menos como produto e mais como **prova do desacoplamento**:
se a mesma análise roda no terminal e no navegador sem duplicar lógica, a arquitetura
está honesta.

## A regra de dependência (inegociável, validada por teste)

```
        ┌─────────────────────────────────────────────┐
        │                  adapters/                  │  conhece core + renderers
        │        streamlit_app.py  ·  cli.py          │
        └──────────────┬───────────────┬──────────────┘
        ┌──────────────▼─────┐  ┌──────▼──────────────┐
        │       core/        │  │     renderers/      │  conhece só core.schema
        │  (não conhece      │◄─┤  texto · streamlit  │
        │   canal nenhum)    │  └─────────────────────┘
        └────────────────────┘
```

- `core/` → não importa nada do projeto além de si mesmo. Nunca conhece canal, UI
  ou renderização.
- `renderers/` → importam somente `core.schema`. Cada renderer converte
  `AnaliseCompleta` para o formato de um canal.
- `adapters/` → um módulo por canal; importam `core` e `renderers`.

**`tests/test_desacoplamento.py` falha se a regra for violada** — ele parseia os
imports de cada arquivo com `ast` e rejeita dependências proibidas. É a arquitetura
como teste, não como documentação.

## Fluxo comum a todo canal

```
adapter recebe input → core.extracao extrai texto
    → core.agente.analisar_curriculo(texto) → AnaliseCompleta
    → renderer do canal exibe
```

## Os dois renderers

- `renderers/texto_renderer.py` — `AnaliseCompleta` → **markdown puro**. Usado pela
  CLI; desenhado desde o início para ser reaproveitado pelo Telegram na Fase 2
  (o que de fato aconteceu — ver feature 03).
- `renderers/streamlit_renderer.py` — componentes `st.*`, com a faixa salarial em
  destaque no topo.
- `renderers/base.py` — protocolo comum + `formatar_reais()`.

Regra de produto aplicada nos dois: **jargão estatístico não vai para a tela**.
p25/mediana/p75 existem no schema e no JSON, mas viram "a maioria ganha entre X e Y"
e "valor típico". O delta é sempre mensal e em R$.

## Os dois adapters

- `adapters/streamlit_app.py` — upload de PDF **ou** texto colado, um botão
  ("Quanto tô valendo?"), uma resposta. Estado por sessão via `st.session_state`
  (nada de estado global compartilhado entre usuários — princípio de isolamento
  que vale para todas as fases). Erros de domínio viram `st.error` amigável.
- `adapters/cli.py` — `uv run cli <arquivo.pdf|txt>`, saída via `rich`
  (`Markdown` + spinner). Único lugar do projeto onde `print`/console é permitido;
  no resto, `logging`.

## O currículo de exemplo (commit `f2a9cf0`)

`exemplos/profile_example.pdf` é um **download real do LinkedIn** ("Salvar como PDF"
no perfil) — o formato que os usuários de verdade enviam, com as manhas de extração
que ele traz. Decisão deliberada: **não gerar CVs sintéticos** (fpdf, reportlab etc.);
testes e demonstrações usam exclusivamente esse arquivo.

## Arquivos

- `adapters/streamlit_app.py`, `adapters/cli.py`
- `renderers/base.py`, `renderers/texto_renderer.py`, `renderers/streamlit_renderer.py`
- `exemplos/profile_example.pdf`
- `pyproject.toml` — console script `cli = "adapters.cli:main"`

## Verificação

- `tests/test_desacoplamento.py` — a regra de dependência como teste
- `uv run cli exemplos/profile_example.pdf` — análise de ponta a ponta no terminal
- `uv run streamlit run adapters/streamlit_app.py` — interface web
