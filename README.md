# 💰 Quanto Tô Valendo

Agente de análise salarial para profissionais de dados brasileiros. Você envia seu currículo (PDF ou texto), o agente cruza o perfil com os dados da pesquisa **State of Data Brazil 2025-2026** (Data Hackers / Bain & Company) e responde em três atos:

1. **O Veredito** — sua faixa salarial estimada, com senioridade justificada por evidências do CV.
2. **O Delta** — quanto o próximo nível paga e quantos R$/mês separam você dele.
3. **O Caminho** — até 3 lacunas concretas + roadmap de 90 dias para fechá-las.

E um *one more thing*: seu resumo profissional reescrito, pronto para colar no LinkedIn.

> Os números salariais vêm exclusivamente do dataset da pesquisa (via tool calling) — o modelo é proibido de estimar valores por conta própria.

## Arquitetura

Ports & adapters: o core não conhece canal nenhum. Cada canal novo é só um adapter + renderer.

```
        ┌─────────────────────────────────────────────┐
        │                  adapters/                  │
        │   streamlit_app.py · cli.py  (Fase 1)       │
        │   telegram.py (F2) · whatsapp.py (F3)       │
        └──────────────┬───────────────┬──────────────┘
                       │ usa           │ usa
        ┌──────────────▼─────┐  ┌──────▼──────────────┐
        │       core/        │  │     renderers/      │
        │ agente (PydanticAI)│  │ texto · streamlit   │
        │ tools → salarios   │◄─┤ (só core.schema)    │
        │ extracao · prompts │  └─────────────────────┘
        └──────────┬─────────┘
                   │ lê
        ┌──────────▼─────────┐
        │ dados/salarios.json│  ← gerado na build a partir
        └────────────────────┘    de dados/state_of_data.md
```

Regra de dependência (validada por `tests/test_desacoplamento.py`): `core/` não importa nada do projeto; `renderers/` importam só `core.schema`; `adapters/` importam ambos.

## Fases

| Fase | Entrega | Status |
|---|---|---|
| **1** | Streamlit + CLI, fluxo stateless | **Esta build** |
| 2 | Telegram + persistência de conversas (SQLite) | Futuro |
| 3 | WhatsApp (Evolution API) + painel admin | Futuro |

## Setup

Requer [uv](https://docs.astral.sh/uv/) e Python 3.12+.

```bash
uv sync
cp .env.example .env   # e preencha ANTHROPIC_API_KEY
```

Variáveis: `ANTHROPIC_API_KEY` (obrigatória), `MODELO_AGENTE` (opcional, default `claude-haiku-4-5`).

## Como rodar

**Interface web:**

```bash
uv run streamlit run adapters/streamlit_app.py
```

**CLI:**

```bash
uv run cli exemplos/profile_example.pdf
```

> `exemplos/profile_example.pdf` é um download real de perfil do LinkedIn ("Salvar como PDF") — o formato que os usuários enviam de verdade, e o único exemplo do projeto.

**Testes e lint** (não gastam API — o agente é testado com o `TestModel` do PydanticAI):

```bash
uv run pytest
uv run ruff check .
```

## Dataset

`dados/salarios.json` é gerado **na build** a partir de `dados/state_of_data.md`: a pesquisa publica salários em faixas, e os percentis (p25/mediana/p75) são derivados por interpolação linear dentro das faixas (teto conservador de R$ 30k na faixa aberta "> R$ 16k"). `n_respondentes` é estimado proporcionalmente sobre os 3.200 respondentes; a `confianca` de cada recorte deriva dele. Quando sair nova edição da pesquisa, basta substituir o `.md` e regerar o JSON — nenhum RAG, nenhuma leitura do markdown em runtime.
