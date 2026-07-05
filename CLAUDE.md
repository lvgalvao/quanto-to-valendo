# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O projeto

**Quanto Tô Valendo** — agente de análise salarial para profissionais de dados. O usuário envia um currículo (PDF ou texto), o agente cruza o perfil com dados da pesquisa State of Data Brazil e responde em três atos: **o Veredito** (faixa salarial), **o Delta** (quanto o próximo nível paga a mais, em R$/mês) e **o Caminho** (gap de até 3 itens + roadmap de 90 dias), com um resumo de LinkedIn como fechamento.

A spec completa é `.llm/prd.md` (v5) — decisões de arquitetura são fechadas; não proponha alternativas de stack. O escopo atual cobre a **Fase 1** (Streamlit + CLI, stateless) e o **adapter de Telegram** da Fase 2 (`adapters/telegram.py`, ainda sem a persistência SQLite — análise stateless, uma por mensagem). WhatsApp/admin (Fase 3) existe só como restrição de arquitetura.

## Comandos

```bash
uv sync                                          # instalar dependências
uv run streamlit run adapters/streamlit_app.py   # interface web
uv run cli exemplos/profile_example.pdf          # análise via terminal
uv run telegram-bot                              # bot do Telegram (polling)
uv run pytest                                    # todos os testes
uv run pytest tests/test_tools.py -k nome_do_teste  # um teste específico
uv run ruff check .                              # lint
uv run ruff format .                             # format
```

Requer `.env` com `ANTHROPIC_API_KEY` (ver `.env.example`). `MODELO_AGENTE` sobrescreve o modelo default (`claude-haiku-4-5`); `TELEGRAM_BOT_TOKEN` (via @BotFather) é obrigatório só para o bot do Telegram. Os testes não gastam API — `test_agente.py` usa o `TestModel` do PydanticAI.

## Arquitetura: ports & adapters

Regra de dependência, validada por `tests/test_desacoplamento.py` (o teste falha se violada):

- `core/` → não importa nada do projeto além de si mesmo. Nunca conhece canal, UI ou renderização.
- `renderers/` → importa somente `core.schema`. Cada renderer converte `AnaliseCompleta` para o formato de um canal (`texto_renderer` = markdown puro, `streamlit_renderer` = componentes `st.*`).
- `adapters/` → um módulo por canal; importa `core` e `renderers`. Novos canais (Telegram, WhatsApp) nascem como novos adapters sem tocar no core.

Fluxo: adapter recebe input → `core.extracao` extrai texto → `core.agente.analisar_curriculo(texto)` retorna `AnaliseCompleta` (Pydantic, structured output) → renderer exibe.

## Regras que não são óbvias pelo código

- **Números salariais vêm exclusivamente da tool** `consultar_faixa_salarial(cargo, senioridade)`, que lê `dados/salarios.json`. O system prompt proíbe o modelo de estimar valores. A tool é chamada ao menos 2× por análise (nível atual + próximo nível, para o delta). Sem match exato → recorte mais próximo com `match_exato=False`.
- **`dados/salarios.json` é gerado na build, não em runtime**, a partir de `dados/state_of_data.md` (percentis derivados por interpolação linear das faixas da pesquisa — ver seção 10 do markdown). Nova edição da pesquisa = substituir o `.md` e regerar o JSON. Nenhum RAG.
- **O system prompt vive em `core/prompts.py`** como constante/função importável (na Fase 3 será sobrescrevível via banco). Não hardcodar prompt dentro do agente.
- **Stateless por construção**: nada de estado global compartilhado entre usuários (variáveis de módulo com dados de CV etc.). No Streamlit, use `st.session_state`.
- **Jargão estatístico não vai para a tela**: p25/mediana/p75 existem no schema e no JSON, mas os renderers traduzem para linguagem humana ("a maioria ganha entre X e Y"). O delta é sempre mensal e em R$.
- **O único currículo de exemplo é `exemplos/profile_example.pdf`** — um download real do LinkedIn ("Salvar como PDF" no perfil), o formato que os usuários de verdade enviam. Não gerar CVs sintéticos (fpdf, reportlab etc.); testes e demonstrações usam exclusivamente esse arquivo.
- **Todo o produto em português brasileiro**: prompts, outputs, mensagens de erro, docstrings, nomes de campos do schema.
- **Gerência de pacotes é uv** (`pyproject.toml`) — nada de pip/requirements.txt/poetry. `print` só na CLI via `rich`; no resto, `logging`.
- **Não rodar `python adapters/telegram.py` diretamente** — o módulo sombrearia o pacote `telegram` da biblioteca (o diretório do script entra no `sys.path`). Sempre via console script: `uv run telegram-bot`. Configuração específica de canal (ex.: `TELEGRAM_BOT_TOKEN`) vive no adapter, nunca em `core/config.py`.
