# Feature 01 — Narrativa em três atos + agente de análise

**Status:** ✅ entregue · **Commits:** `7e1ab22` (PRD v5), `ae1cd21` (core)

## O que é

O coração do produto: o usuário envia um currículo e recebe **uma** resposta — "quanto
tô valendo?" — estruturada como narrativa em três atos, mais um fechamento:

1. **O Veredito** — faixa salarial do perfil, senioridade estimada e justificativa
   citando evidências do CV. O número que a pessoa veio buscar.
2. **O Delta** — quanto o próximo nível paga a mais, **sempre em R$/mês**. É o clímax
   emocional: não "você vale X", mas "você está deixando R$ Y por mês na mesa".
3. **O Caminho** — no máximo 3 lacunas concretas + roadmap de 90 dias que as ataca.
4. **One more thing** — o resumo profissional reescrito, pronto para o LinkedIn.
   Presente de despedida, sempre por último.

## A skill `steve-jobs` e o PRD v5

A revisão do PRD para a v5 (commit `7e1ab22`, "output vira narrativa em três atos")
foi lapidada com a skill de persona **`.claude/skills/steve-jobs/SKILL.md`** — um agente
que pensa produto com a estrutura cognitiva de Jobs. As digitais dela estão nos
princípios inegociáveis do produto:

- **Estrutura de keynote** no output: tensão em camadas (Veredito → Delta → Caminho)
  e o gancho **"one more thing"** como clímax final — o padrão narrativo das
  apresentações de Jobs (seção 6.1 da skill).
- **"Foco é dizer não"**: uma pergunta, uma resposta. Sem "pontos fortes/fracos"
  genéricos — se não muda o que a pessoa faz segunda de manhã, corta.
- **Números em linguagem humana**: percentil é jargão de estatístico; na tela vira
  "a maioria dos profissionais como você ganha entre X e Y" (o equivalente de
  "1000 músicas no seu bolso" em vez de "5 GB").
- **Zero configuração**: o usuário não escolhe cargo nem senioridade — o agente
  infere do CV. Um input, um botão, uma resposta.

## Decisões técnicas (fechadas no PRD)

| Decisão | Escolha | Por quê |
|---|---|---|
| Framework de agente | PydanticAI + Anthropic API | Structured output nativo com retry automático em falha de validação |
| Modelo default | `claude-haiku-4-5` (env `MODELO_AGENTE` sobrescreve) | Barato e suficiente para extração + classificação |
| Números salariais | **Exclusivamente via tool** `consultar_faixa_salarial(cargo, senioridade)` | O system prompt proíbe o modelo de estimar valores; elimina alucinação de salário |
| Dataset | `dados/salarios.json` **gerado na build** a partir de `dados/state_of_data.md` | Percentis (p25/mediana/p75) derivados por interpolação linear das faixas da pesquisa; nenhum RAG, nenhuma leitura do markdown em runtime |
| Contrato de saída | `AnaliseCompleta` (Pydantic) | Schema é o contrato entre core e renderers; gap limitado a 3 itens por validação |
| System prompt | `core/prompts.py`, importável | Na Fase 3 será sobrescrevível via banco — não pode estar hardcoded no agente |

## Fluxo da análise

```
texto do CV → agente PydanticAI (system prompt + rubrica de senioridade)
    ├─ tool: consultar_faixa_salarial(cargo, senioridade estimada)   ← Veredito
    ├─ tool: consultar_faixa_salarial(cargo, próximo nível)          ← Delta
    └─ output validado: AnaliseCompleta
```

A tool é chamada **ao menos 2×** por análise. Sem match exato no dataset → devolve o
recorte mais próximo com `match_exato=False` (os renderers sinalizam isso na tela).

## Arquivos

- `core/schema.py` — `AnaliseCompleta`, `FaixaSalarial`, `Senioridade`, `Confianca`, `PROXIMO_NIVEL`
- `core/agente.py` — agente PydanticAI (`analisar_curriculo(texto)`), cacheado com `lru_cache`
- `core/tools.py` — `consultar_faixa_salarial()` lendo `dados/salarios.json`
- `core/prompts.py` — system prompt + rubrica de senioridade
- `core/extracao.py` — PDF/texto → str (`pypdf`); PDF escaneado → `PDFSemTextoError`
- `core/erros.py` — `ErroDeDominio` e filhos (adapters traduzem em mensagem amigável)
- `core/config.py` — `.env` via pydantic-settings
- `dados/state_of_data.md` → `dados/salarios.json` — fonte e dataset derivado

## Verificação

- `tests/test_schema.py` — contratos (gap ≤ 3, staff sem próximo nível, progressão)
- `tests/test_tools.py` — consulta com fixture do JSON, match aproximado
- `tests/test_agente.py` — `TestModel` do PydanticAI (**não gasta API**)
- `tests/test_extracao.py` — extração e erro de PDF sem texto
