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

## Design system

A resposta é sempre a mesma narrativa, em qualquer canal — o que muda é só a materialização. Quem garante isso são os renderers: todos seguem os mesmos tokens.

```mermaid
flowchart TB
    schema["core.schema.AnaliseCompleta<br/>(o contrato — único input de qualquer renderer)"]

    subgraph narrativa["A narrativa — ordem fixa, sem exceção"]
        direction TB
        ato1["💰 Ato 1 — O Veredito<br/>&quot;Quanto você tá valendo&quot;<br/>valor típico + faixa da maioria"]
        ato2["📈 Ato 2 — O Delta<br/>&quot;O que está na mesa&quot;<br/>R$/mês que o próximo nível paga a mais"]
        ato3["🛣️ Ato 3 — O Caminho<br/>&quot;O caminho&quot;<br/>até 3 lacunas + roadmap de 90 dias"]
        omt["✨ One more thing<br/>resumo pronto para o LinkedIn — sempre por último"]
        ato1 --> ato2 --> ato3 --> omt
    end

    subgraph voz["Voz e linguagem (valem em todo ato)"]
        direction TB
        regras["pt-BR coloquial · zero jargão estatístico<br/>delta sempre mensal em R$ · formatar_reais()<br/>avisos de honestidade com formato fixo"]
    end

    schema --> narrativa
    voz -.regem.- narrativa

    narrativa --> tr["texto_renderer<br/>markdown puro"]
    narrativa --> sr["streamlit_renderer<br/>componentes st.*"]

    tr --> cli["🖥️ CLI<br/>rich.Markdown"]
    tr --> tg["📨 Telegram<br/>HTML, mensagens ≤ 4096"]
    sr --> web["🌐 Web<br/>st.metric · st.warning · st.code"]
```

### A narrativa (ordem fixa, sem exceção)

| Ato | Token | Título | Papel |
|---|---|---|---|
| 1 — O Veredito | 💰 | "Quanto você tá valendo" | O número que a pessoa veio buscar: valor típico em destaque + faixa da maioria |
| 2 — O Delta | 📈 | "O que está na mesa" | O clímax emocional: quanto o próximo nível paga a mais, em R$/mês |
| 3 — O Caminho | 🛣️ | "O caminho" | Até 3 lacunas ("O que fecha o gap") + "Roadmap de 90 dias" |
| Fechamento | ✨ | "One more thing" | Resumo reescrito, pronto para colar no LinkedIn — sempre por último |

### Voz e linguagem

- **Português brasileiro, direto e coloquial** — "quanto você tá valendo", nunca "sua remuneração estimada".
- **Jargão estatístico não vai para a tela.** p25/mediana/p75 existem no schema, mas viram "a maioria dos profissionais como você ganha entre X e Y" e "valor típico".
- **O delta é sempre mensal e em R$** — R$ 2.400/mês dói mais que "28% a.a.".
- **Dinheiro no padrão brasileiro, sem centavos**: `formatar_reais()` em `renderers/base.py` (`R$ 9.302`). Todo valor monetário passa por ela.
- **Honestidade tem formato fixo**: recorte aproximado ganha aviso explícito (⚠️ / `st.warning`); fonte e confiança aparecem em letra pequena com o aviso de estimativa; perfil staff recebe mensagem própria ("Você está no topo da tabela") em vez de um delta vazio.

### Materialização por canal

| Elemento | Streamlit | CLI / Telegram (via `texto_renderer`) |
|---|---|---|
| Título de ato | `st.header` com emoji | `#` markdown (Telegram converte para `<b>`) |
| Número-destaque | `st.metric` (delta usa o `delta=` nativo) | `##` markdown |
| Aviso de recorte aproximado | `st.warning` | linha com ⚠️ em itálico |
| Fonte + estimativa | `st.caption` | itálico |
| Resumo do LinkedIn | `st.code` (fácil de copiar) | blockquote (`>` / `<blockquote>`) |
| Separação entre atos | `st.divider` | parágrafos |

Canal novo = novo renderer que expressa **estes mesmos tokens** com os componentes nativos do canal — a narrativa, a ordem e a linguagem não se negociam.

## Fases

| Fase | Entrega | Status |
|---|---|---|
| **1** | Streamlit + CLI, fluxo stateless | **Entregue** |
| 2 | Telegram + persistência de conversas (SQLite) | **Bot entregue** (stateless); persistência futura |
| 3 | WhatsApp (Evolution API) + painel admin | Futuro |

## Setup

Requer [uv](https://docs.astral.sh/uv/) e Python 3.12+.

```bash
uv sync
cp .env.example .env   # e preencha ANTHROPIC_API_KEY
```

Variáveis: `ANTHROPIC_API_KEY` (obrigatória), `MODELO_AGENTE` (opcional, default `claude-haiku-4-5`), `TELEGRAM_BOT_TOKEN` (obrigatória só para o bot do Telegram — crie o bot com o [@BotFather](https://t.me/BotFather)).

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

**Bot do Telegram** (polling — não precisa de servidor público):

```bash
uv run telegram-bot
```

No chat, envie `/start` para as instruções; o bot aceita o PDF do LinkedIn ou o texto do currículo colado na conversa. A resposta reaproveita o `texto_renderer` e é fatiada em mensagens de até 4096 caracteres (limite do Telegram).

**Testes e lint** (não gastam API — o agente é testado com o `TestModel` do PydanticAI):

```bash
uv run pytest
uv run ruff check .
```

## Dataset

`dados/salarios.json` é gerado **na build** a partir de `dados/state_of_data.md`: a pesquisa publica salários em faixas, e os percentis (p25/mediana/p75) são derivados por interpolação linear dentro das faixas (teto conservador de R$ 30k na faixa aberta "> R$ 16k"). `n_respondentes` é estimado proporcionalmente sobre os 3.200 respondentes; a `confianca` de cada recorte deriva dele. Quando sair nova edição da pesquisa, basta substituir o `.md` e regerar o JSON — nenhum RAG, nenhuma leitura do markdown em runtime.
