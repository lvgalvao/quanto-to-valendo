# PRD — Quanto Tô Valendo
**Agente de análise salarial para profissionais de dados**
**Trilha Claude Code · Aula 08 · Jornada de Dados**
**Versão 5 — spec para desenvolvimento via Claude Code (`/init`)**

> **Instrução para o Claude Code:** este documento é a spec do projeto. Todas as decisões de arquitetura já estão tomadas — não proponha alternativas de stack ou estrutura. O escopo desta build é **exclusivamente a Fase 1 (interface)**. As Fases 2 e 3 existem no documento apenas para orientar as decisões de arquitetura; não implemente nada delas. Meta: projeto funcional em ~2 horas de desenvolvimento assistido.

---

## 1. O Produto

O usuário envia seu currículo (PDF ou texto). O agente analisa o perfil, cruza com os dados salariais da pesquisa **State of Data Brazil (Data Hackers)** e responde a pergunta: **"quanto tô valendo?"**

A resposta é uma **narrativa em três atos** — nesta ordem, sem exceção:

1. **O Veredito** — a faixa salarial do perfil, com senioridade estimada e justificativa citando evidências do CV. Fonte citada. É o número que a pessoa veio buscar.
2. **O Delta** — quanto o próximo nível paga e **quanto dinheiro por mês separa a pessoa dele** (diferença entre as medianas, em R$). Este é o clímax emocional do produto: não "você vale X", mas "você está deixando R$ Y por mês na mesa". Destaque visual equivalente ao Veredito.
3. **O Caminho** — o que fecha esse gap: no máximo 3 lacunas concretas (habilidades/tecnologias/experiências, relativas ao próximo nível) e um roadmap de 90 dias que as ataca.

**One more thing:** depois da análise, o resumo profissional reescrito — pronto para colar no LinkedIn. É o presente de despedida, não parte da análise. Aparece por último, sempre.

### Princípios de produto (inegociáveis)

- **Uma pergunta, uma resposta.** O produto responde "quanto tô valendo — e como passo a valer mais". Qualquer output que não sirva a isso é ruído e fica de fora. Sem "pontos fortes/pontos fracos" genéricos: se não muda o que a pessoa faz segunda-feira de manhã, corta.
- **Números em linguagem humana.** Percentil é jargão de estatístico. Na interface, p25/p75 viram "a maioria dos profissionais como você ganha entre X e Y"; a mediana é "o valor típico". Os percentis existem no schema e no JSON — nunca na tela.
- **O delta é sempre mensal e em reais.** R$ 2.400/mês dói mais que "28% a.a.". Concretude gera ação.
- **Zero configuração.** O usuário não escolhe cargo nem senioridade — o agente infere do CV. Um input, um botão, uma resposta.

## 2. Fases do Projeto (contexto de arquitetura)

| Fase | Entrega | Status |
|---|---|---|
| **Fase 1 (esta build)** | Interface web local (Streamlit) + CLI de teste — fluxo stateless | **Escopo atual** |
| Fase 2 | Telegram (python-telegram-bot, polling) + persistência de conversas (SQLite) | Futuro — não implementar |
| Fase 3 | WhatsApp (Evolution API) + **painel admin** (histórico de conversas, agente liga/desliga, edição de system prompt, seleção de modelo) | Futuro — não implementar |

A arquitetura é **ports & adapters**: o core não conhece canal nenhum. Cada fase adiciona apenas um novo módulo em `adapters/` e um renderer em `renderers/`, sem alterar o core. Essa restrição é inegociável e deve ser validada por teste.

## 3. Decisões de Arquitetura (fechadas)

1. **Linguagem/gestão:** Python 3.12+, gerenciado com **uv** (`pyproject.toml`). Nada de pip/requirements.txt/poetry.
2. **Agente:** **PydanticAI** com **Anthropic API**. Modelo default `claude-haiku-4-5`, sobrescrevível via env `MODELO_AGENTE`.
3. **Structured output:** o agente retorna `AnaliseCompleta` (Pydantic). Validação falhou → retry automático do PydanticAI.
4. **Dados de mercado via tool calling:** o agente chama a tool `consultar_faixa_salarial(cargo, senioridade)` que lê `dados/salarios.json`. **Os números de salário vêm exclusivamente da tool** — o system prompt proíbe o modelo de estimar valores por conta própria. A tool é chamada (ao menos) duas vezes por análise: senioridade estimada **e** próximo nível, para calcular o delta. Sem match no dataset → devolver o recorte mais próximo, sinalizado no output.
5. **Dataset pronto, não gerado em runtime:** a fonte é `dados/state_of_data.md` (dados salariais da pesquisa em markdown, versionado no repo). **Durante a build**, o Claude Code lê esse arquivo e gera `dados/salarios.json` no formato de `FaixaSalarial` — é uma tarefa de estruturação de dados feita uma vez, não código de runtime. O agente consulta apenas o JSON. Nenhum RAG, nenhuma leitura do markdown em produção. Se o `state_of_data.md` ainda não estiver no repo no momento da build, gerar um `salarios.json` **placeholder claramente marcado como fictício** cobrindo analista/engenheiro/cientista de dados × 4 senioridades.
6. **Interface da Fase 1:** **Streamlit** (`adapters/streamlit_app.py`) — upload de PDF ou colagem de texto, botão "Quanto tô valendo?", resultado renderizado na tela com a faixa salarial em destaque no topo.
7. **CLI de desenvolvimento:** `adapters/cli.py` com `rich` — roda a mesma análise no terminal. Existe como prova do desacoplamento e para testes rápidos sem subir o Streamlit.
8. **Extração de PDF:** `pypdf` no core (`core/extracao.py`). PDF sem texto extraível → erro de domínio `PDFSemTextoError` tratado pelo adapter com mensagem amigável.
9. **Configuração:** `.env` + `pydantic-settings`. Variáveis: `ANTHROPIC_API_KEY` (obrigatória), `MODELO_AGENTE` (opcional). `.env.example` versionado.
10. **Qualidade:** ruff (lint+format), type hints em tudo, pytest. Logging via `logging` padrão; `print` só na CLI via `rich`.
11. **Idioma:** todo o produto (prompts, outputs, mensagens, docstrings) em **português brasileiro**.
12. **Isolamento de sessão por conversa (princípio para Fases 2/3):** toda interação em canal de mensageria será chaveada por `(canal, id_conversa)` — o contexto de um contato de WhatsApp/Telegram **nunca** vaza para outro. A Fase 1 é stateless (uma análise por requisição, sem histórico), o que já satisfaz o princípio por construção. Nada nesta build pode assumir estado global compartilhado entre usuários (ex.: variáveis de módulo com dados do CV analisado); o Streamlit deve usar `st.session_state`.
13. **Exemplo de currículo é download real do LinkedIn:** o único exemplo do projeto é `exemplos/profile_example.pdf` — o PDF exportado pelo próprio LinkedIn ("Salvar como PDF" no perfil), que é o formato que os usuários reais vão enviar. **Não gerar CVs sintéticos** (fpdf, reportlab etc.): testes e demonstrações usam exclusivamente esse arquivo.
14. **Admin é um adapter (princípio para Fase 3):** o painel administrativo (histórico de mensagens, liga/desliga do agente, edição do system prompt, seleção de modelo) será apenas mais um adapter lendo o mesmo repositório de conversas — nunca um sistema paralelo. Consequência para esta build: o system prompt vive em `core/prompts.py` como função/constante importável, não hardcoded dentro do agente, para no futuro poder ser sobrescrito por configuração vinda do banco.

## 4. Estrutura de Pastas (fechada)

```
quanto-to-valendo/
├── pyproject.toml
├── .env.example
├── README.md
├── dados/
│   ├── state_of_data.md         # fonte (dados salariais da pesquisa em markdown)
│   └── salarios.json            # gerado na build a partir do .md; consultado pela tool
├── core/                        # ← nunca importa nada de adapters/ ou renderers/
│   ├── __init__.py
│   ├── agente.py                # agente PydanticAI + registro da tool
│   ├── tools.py                 # consultar_faixa_salarial()
│   ├── schema.py                # AnaliseCompleta, FaixaSalarial, Senioridade
│   ├── prompts.py               # system prompt + rubrica de senioridade
│   ├── extracao.py              # PDF/texto → str
│   └── erros.py                 # PDFSemTextoError, PerfilSemMatchError...
├── adapters/                    # ← um módulo por canal; conhece core e renderers
│   ├── __init__.py
│   ├── streamlit_app.py         # Fase 1
│   └── cli.py                   # Fase 1 (dev/teste)
│   # telegram.py                → Fase 2 (não criar)
│   # whatsapp.py                → Fase 3 (não criar)
├── renderers/                   # ← AnaliseCompleta → formato do canal
│   ├── __init__.py
│   ├── base.py                  # protocolo Renderer (render(analise) -> saída)
│   ├── streamlit_renderer.py    # componentes st.*
│   └── texto_renderer.py        # markdown puro (CLI hoje; Telegram reaproveita na Fase 2)
├── tests/
│   ├── test_schema.py
│   ├── test_tools.py            # consulta com fixture do JSON
│   ├── test_extracao.py
│   ├── test_agente.py           # TestModel do PydanticAI (sem chamar API)
│   └── test_desacoplamento.py   # garante que core/ não importa adapters/renderers
└── exemplos/
    └── profile_example.pdf      # download real de perfil do LinkedIn — único exemplo do projeto
```

**Regra de dependência (validar com teste):** `core/` → não importa nada do projeto além de si mesmo. `renderers/` → importa só `core.schema`. `adapters/` → importa `core` e `renderers`. Na Fase 2, o Telegram nasce como `adapters/telegram.py` + reaproveita `texto_renderer` — zero mudança no core.

## 5. Contratos Principais

```python
# core/schema.py (resumo dos campos — detalhar tipos na implementação)
class FaixaSalarial(BaseModel):
    cargo: str
    senioridade: Senioridade          # enum: junior | pleno | senior | staff
    p25: float
    mediana: float
    p75: float
    n_respondentes: int
    fonte: str                        # "State of Data Brazil <ano>"
    confianca: Confianca              # alta | media | baixa (função de n_respondentes)

class AnaliseCompleta(BaseModel):
    # Ato 1 — O Veredito
    faixa_salarial: FaixaSalarial
    recorte_utilizado: str            # ex: "Engenheiro de Dados / Pleno"
    match_exato: bool                 # False → recorte aproximado, sinalizar no render
    senioridade_estimada: Senioridade
    justificativa_senioridade: str    # cita evidências do CV

    # Ato 2 — O Delta (clímax do produto)
    faixa_proximo_nivel: FaixaSalarial | None  # None se já está no topo (staff)
    delta_mensal: float | None        # mediana(próximo) - mediana(atual), em R$/mês

    # Ato 3 — O Caminho
    gap_para_proximo_nivel: list[str] # máx 3 itens, concretos, relativos ao próximo nível
    roadmap_90_dias: list[str]        # ataca diretamente os itens do gap

    # One more thing
    resumo_melhorado: str             # pronto para colar no LinkedIn; renderizado por último

# Perfil já no topo (staff): faixa_proximo_nivel=None, delta_mensal=None;
# gap e roadmap viram "como sustentar/expandir o nível" — o render troca o Ato 2
# por reconhecimento ("você está no topo da tabela"), nunca esconde a seção.

# core/agente.py
def analisar_curriculo(texto: str) -> AnaliseCompleta: ...
```

`dados/salarios.json`: lista de objetos no formato de `FaixaSalarial` (sem `confianca`, que é derivada). Se o arquivo real ainda não existir na build, gerar um **placeholder claramente marcado como fictício** cobrindo os cargos analista/engenheiro/cientista de dados × 4 senioridades, para o fluxo funcionar de ponta a ponta.

## 6. Requisitos e Critérios de Aceite (Fase 1)

**R1. Core de análise**
- [ ] `analisar_curriculo(texto)` retorna `AnaliseCompleta` validada
- [ ] Números salariais (faixa atual **e** próximo nível) vêm exclusivamente do retorno da tool; `delta_mensal` é a diferença entre as medianas retornadas pela tool
- [ ] Perfil sem match exato → `match_exato=False` + recorte mais próximo
- [ ] Perfil no topo (staff) → `faixa_proximo_nivel=None`, `delta_mensal=None`; gap e roadmap orientados a sustentar o nível
- [ ] Nenhum campo vazio: falta de informação no CV é declarada no próprio campo
- [ ] `gap_para_proximo_nivel` tem no máximo 3 itens, concretos e relativos ao próximo nível — o system prompt impõe esse limite

**R2. Interface Streamlit**
- [ ] Upload de PDF **ou** textarea para colar texto — um input, um botão, zero configuração
- [ ] Spinner "analisando..." durante o processamento
- [ ] **Ato 1:** faixa salarial em destaque no topo, em linguagem humana ("a maioria dos profissionais como você ganha entre X e Y; o valor típico é Z") — sem os termos p25/mediana/p75 na tela — com fonte e disclaimer discreto de estimativa
- [ ] **Ato 2:** delta em destaque equivalente ao Ato 1 — "no próximo nível, você valeria R$ Y — R$ Z a mais por mês"; perfil no topo → mensagem de reconhecimento no lugar
- [ ] **Ato 3:** gap (máx 3) e roadmap de 90 dias, nessa ordem
- [ ] `match_exato=False` exibe aviso do recorte aproximado
- [ ] **One more thing:** `resumo_melhorado` por último, em bloco com botão de copiar (`st.code`)
- [ ] PDF sem texto → mensagem amigável, nunca traceback

**R3. CLI**
- [ ] `uv run cli exemplos/profile_example.pdf` imprime a análise com `rich`
- [ ] Mesmo input → mesma `AnaliseCompleta` que o Streamlit

**R4. Qualidade**
- [ ] `uv run ruff check .` e `uv run pytest` passam
- [ ] `test_desacoplamento.py` falha se `core/` importar `adapters/` ou `renderers/`
- [ ] `test_agente.py` usa `TestModel` do PydanticAI (não gasta API)
- [ ] README: o que é, diagrama da arquitetura, fases do projeto, setup (`uv sync`, `.env`), como rodar Streamlit e CLI

**Fora do escopo desta build (não implementar):** Telegram, WhatsApp, persistência/banco, painel admin, deploy, autenticação, histórico, análise de vaga, gráficos.

## 7. Roteiro de Build (~2h com Claude Code)

| Etapa | ~Tempo | Entrega |
|---|---|---|
| 1. `/init` + esqueleto (pyproject, pastas, schema, erros) | 15 min | Estrutura + contratos |
| 2. Estruturar `state_of_data.md` → `salarios.json` + tool + testes da tool | 20 min | R1 parcial |
| 3. Agente PydanticAI + prompts/rubrica + TestModel | 30 min | R1 completo |
| 4. `texto_renderer` + CLI → primeira análise de ponta a ponta | 15 min | R3 |
| 5. Renderer + app Streamlit | 25 min | R2 |
| 6. Testes finais, ruff, README | 15 min | R4 |

## 8. Fora da Build, mas no Radar (não implementar)

- **Fase 2 — Telegram + persistência:** `adapters/telegram.py`, reusa `texto_renderer`, atenção ao limite de 4096 caracteres. Nasce junto o repositório de conversas (SQLite): tabelas `conversas (canal, id_conversa, ...)` e `mensagens (id_conversa, papel, conteudo, timestamp)`, com isolamento total de contexto por `(canal, id_conversa)`.
- **Fase 3 — WhatsApp + painel admin:** `adapters/whatsapp.py` via Evolution API. Painel admin (Streamlit ou Next.js) como adapter sobre o repositório: lista de conversas com histórico de mensagens, toggle "agente ativo" (desligado → mensagens são ignoradas/encaminhadas a humano), edição do system prompt e seleção de modelo pela interface, configurações persistidas no banco.
- Atualização do dataset quando sair nova edição do State of Data (substituir o `.md` e regerar o JSON).
- Comando/aba "análise × vaga", gráfico da posição na distribuição salarial, observabilidade com Logfire, deploy.

---

**Status:** v5 · **Owner:** Luciano · **Consumo:** Claude Code via `/init`, escopo = Fase 1