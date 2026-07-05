# Feature 03 — Adapter do Telegram (Fase 2, stateless)

**Status:** ✅ entregue e validado em produção (bot `@ClaudeCodeTrilha_bot` no ar) ·
**Commit:** em aberto na branch `main`

## O que é

O terceiro canal do produto: um bot do Telegram que recebe o currículo (PDF do
LinkedIn ou texto colado na conversa) e responde a mesma análise em três atos.
Materializa a promessa da arquitetura: **zero mudança no core** — o Telegram nasceu
como `adapters/telegram.py` reaproveitando o `texto_renderer` da Fase 1, exatamente
como o PRD previu.

## Decisão de escopo

O PRD prevê a Fase 2 como "Telegram + persistência de conversas (SQLite)". Decidimos
(decisão do owner nesta build) entregar **só o adapter, stateless**: cada mensagem é
uma análise independente, sem banco. A persistência (tabelas `conversas` e `mensagens`,
isolamento por `(canal, id_conversa)`) fica para uma etapa futura — ela só tem uso
real no painel admin da Fase 3, já que a análise em si não precisa de histórico.

## Decisões técnicas

| Decisão | Escolha | Por quê |
|---|---|---|
| Biblioteca | `python-telegram-bot` v22, **polling** | Fechado no PRD; polling dispensa servidor público/webhook |
| Renderização | Reaproveita `texto_renderer` + conversão markdown → HTML no adapter | O Telegram não entende `#` nem `**`; a conversão é responsabilidade do canal, não do renderer |
| Limite de mensagem | `dividir_em_mensagens()` fatia em ≤ 4096 chars, **em fronteiras de parágrafo** | Limite da API; quebrar por parágrafo evita partir tags HTML ao meio |
| Configuração | `ConfiguracaoTelegram` (pydantic-settings) **dentro do adapter**, lendo `TELEGRAM_BOT_TOKEN` do `.env` | "Core não conhece canal" vale também para config — token de canal nunca entra em `core/config.py` |
| Concorrência | Análise roda em `asyncio.to_thread` | O core expõe API síncrona (`run_sync`); a thread evita travar o event loop e conversas simultâneas não se bloqueiam |
| Stateless | Nenhum estado de módulo com dados de CV | Princípio de isolamento do PRD (decisão 12), satisfeito por construção |

## Experiência no chat

- `/start`, `/ajuda`, `/help` → boas-vindas com instruções (PDF do LinkedIn ou texto).
- **PDF** → download via API, extração, análise; "🔍 Analisando..." aparece durante
  o processamento e é substituído pelo resultado.
- **Texto** → tratado como currículo; menos de 200 caracteres recebe orientação
  amigável em vez de gastar API com "oi".
- **Documento não-PDF** → mensagem explicando que só PDF é aceito.
- **Erros de domínio** (ex.: PDF escaneado, `PDFSemTextoError`) → a mensagem do
  próprio erro; erro inesperado → mensagem genérica + `logger.exception`.

## Armadilha documentada: sombreamento do pacote `telegram`

`adapters/telegram.py` **não tem bloco `__main__` de propósito**: rodar
`python adapters/telegram.py` colocaria `adapters/` no `sys.path[0]` e o módulo
sombrearia o pacote `telegram` da biblioteca. O único caminho suportado é o console
script `uv run telegram-bot` (registrado no `pyproject.toml`). Regra registrada
também no `CLAUDE.md`.

## Como rodar

```bash
# 1. Criar o bot com o @BotFather e copiar o token
# 2. Adicionar ao .env:  TELEGRAM_BOT_TOKEN=123456:ABC...
uv run telegram-bot        # sobe em polling; Ctrl+C encerra
```

## Arquivos

- `adapters/telegram.py` — handlers, conversão HTML, fatiamento, config do canal
- `tests/test_telegram.py` — 9 testes das funções puras
- `pyproject.toml` — dependência `python-telegram-bot>=21` + script `telegram-bot`
- `.env.example`, `CLAUDE.md`, `README.md` — atualizados

## Verificação

- `uv run pytest tests/test_telegram.py` — conversão markdown → HTML (títulos → `<b>`,
  itálico → `<i>`, citação → `<blockquote>`, escape de `&`/`<`/`>`) e fatiamento
  (nenhuma parte > 4096, conteúdo preservado, corte duro em bloco gigante), incluindo
  um render completo de `AnaliseCompleta` real. Nada de rede nem API.
- Smoke test real: boot autenticou na API (`getMe` 200), polling ativo, análise de
  ponta a ponta validada manualmente no chat.

## Próximo passo natural (não implementado)

Repositório de conversas em SQLite — `conversas (canal, id_conversa, ...)` e
`mensagens (id_conversa, papel, conteudo, timestamp)` — completando a Fase 2 e
preparando o painel admin da Fase 3 (que nascerá como mais um adapter sobre o
mesmo repositório).
