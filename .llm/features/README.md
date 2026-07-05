# Features do Quanto Tô Valendo

Registro das features entregues até aqui, na ordem em que nasceram. Cada documento
descreve o que a feature é, as decisões tomadas (e por quê), os arquivos envolvidos
e como verificá-la. A spec-mãe continua sendo o [`../prd.md`](../prd.md) (v5).

| # | Feature | Entrega | Status |
|---|---|---|---|
| 01 | [Narrativa em três atos + agente de análise](feature-01-narrativa-e-agente.md) | PRD v5 (lapidado com a skill `steve-jobs`) + core: dataset, tool, agente PydanticAI, schema | ✅ Entregue |
| 02 | [Canais da Fase 1: Streamlit e CLI](feature-02-canais-fase-1.md) | Ports & adapters, renderers, interface web, CLI, teste de desacoplamento | ✅ Entregue |
| 03 | [Adapter do Telegram (Fase 2, stateless)](feature-03-adapter-telegram.md) | Bot em polling reaproveitando o `texto_renderer`; persistência SQLite adiada | ✅ Entregue |

Linha do tempo (git):

```
20d206e  Commit inicial
7e1ab22  Revisa PRD para v5: output vira narrativa em três atos   ← feature 01 (produto)
ae1cd21  Implementa Fase 1: agente, CLI e interface Streamlit     ← features 01 (core) e 02
f2a9cf0  Usa download do LinkedIn como único currículo de exemplo ← feature 02
(atual)  Adapter do Telegram                                      ← feature 03
```
