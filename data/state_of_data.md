# State of Data Brazil 2025–2026 — Base de Conhecimento

> Documento derivado do relatório oficial da pesquisa **State of Data Brazil 2025-2026** (Data Hackers + Bain & Company).
> Uso: fonte de referência do agente "Quanto Tô Valendo" e insumo para geração do `dados/salarios.json`.
> Fonte a citar nos outputs do agente: **"State of Data Brazil 2025-2026 (Data Hackers / Bain & Company)"**.

---

## 1. Metadados da pesquisa

| Campo | Valor |
|---|---|
| Edição | 2025–2026 (5ª edição da parceria Data Hackers + Bain) |
| Período de coleta | 14/out/2025 a 18/dez/2025 |
| Respondentes | 3.200 profissionais brasileiros de dados |
| Papéis cobertos | Analista de Dados, Cientista de Dados, Engenheiro de Dados/ML, Analista de Negócios, Gestores |
| Níveis cobertos | Júnior, Pleno, Sênior, Especialista/Staff, Gestor |
| Exclusões da amostra | Desempregados, apenas estudantes, quem não informou situação de trabalho |
| Moeda dos salários | R$ (reais/mês, valores brutos reportados pelos respondentes) |

**Limitação importante:** a pesquisa reporta remuneração em **faixas** (< R$2k, R$2–4k, R$4–6k, R$6–8k, R$8–12k, R$12–16k, > R$16k), não em percentis. Ver seção 10 para orientação de como derivar p25/mediana/p75.

---

## 2. Números-chave (sumário executivo)

- Remuneração média cresceu **+6,7%** entre 2024 e 2025 (inflação oficial no período: 4,26%).
- **51,3%** participaram de entrevistas de emprego nos 6 meses anteriores; dos que participaram, 17% foram aprovados e mudaram de emprego; **59,2%** dos aprovados optaram por mudar.
- Principal critério para escolha de empresa: **remuneração (83,4% das menções)**; segundo: flexibilidade de trabalho remoto (56,6%).
- Trabalho ficou mais presencial: 100% remoto caiu de 45,7% para **39,6%**; 100% presencial subiu de 16,3% para **20,7%**; híbrido com dias fixos subiu de 17,4% para 20,1%.
- Se a empresa voltar ao 100% presencial, **71,6%** procurariam outra oportunidade (híbrida ou remota).
- **25%** presenciaram layoffs em 2025 (vs 29,5% em 2024).
- IA generativa: **90%** dizem que a empresa trabalha o tema; **98%** usam ferramentas de IA para produtividade; **42%** têm soluções pagas pela empresa (vs 20% na edição anterior).
- Insatisfação com a empresa atual: **30,9%**. Principal motivo: falta de oportunidades de crescimento (67,1%).

---

## 3. Remuneração (seção central para o agente)

### 3.1 Distribuição salarial por nível de cargo (2025) — Figura 23

Faixas em R$/mês. Percentual de respondentes em cada faixa:

| Faixa | Júnior | Pleno | Sênior | Especialista/Staff | Gestor |
|---|---|---|---|---|---|
| < R$ 2k | 21,9% | 1,4% | 0,4% | 0,6% | 0,8% |
| R$ 2k–4k | 36,2% | 8,8% | 2,0% | 2,3% | 1,9% |
| R$ 4k–6k | 23,8% | 20,9% | 3,9% | ~0% | 3,3% |
| R$ 6k–8k | 9,3% | 25,2% | 9,2% | 13,6% | 5,4% |
| R$ 8k–12k | 7,5% | 32,6% | 32,4% | 26,1% | 12,5% |
| R$ 12k–16k | 0,2% | 8,2% | 23,5% | — (agrupado acima) | 16,6% |
| > R$ 16k | 1,2% | 3,0% | 28,7% | 57,4% | 59,4% |

Leituras diretas do relatório (texto, alta confiança):
- **Júnior:** 58,1% ganham até R$ 4 mil/mês.
- **Pleno:** 57,7% concentrados entre R$ 6 mil e R$ 12 mil/mês.
- **Sênior:** 52,2% ganham mais de R$ 12 mil/mês.
- **Especialista/Staff:** 57,4% ganham acima de R$ 16 mil/mês.
- **Gestor:** 59,4% ganham acima de R$ 16 mil/mês.
- Há **alta dispersão** salarial dentro de todos os níveis.

### 3.2 Distribuição salarial por função (todas as senioridades) — Figura 25

| Faixa | Analista de Dados | Cientista de Dados | Engenheiro de Dados / ML |
|---|---|---|---|
| < R$ 2k | 5,6% | 3,4% | 1,7% |
| R$ 2k–4k | 16,4% | 3,7% | 6,5% |
| R$ 4k–6k | 21,2% | 7,4% | 9,4% |
| R$ 6k–8k | 19,9% | 13,1% | 11,8% |
| R$ 8k–12k | 25,3% | 35,0% | 27,2% |
| R$ 12k–16k | 6,7% | 19,7% | 17,8% |
| > R$ 16k | 4,9% | 17,7% | 25,7% |

Leituras diretas do texto:
- Acima de R$ 12 mil/mês: **11,6%** dos analistas de dados, **37,3%** dos cientistas de dados, **43,5%** dos engenheiros de dados/ML.
- A maior equiparação salarial é entre cientistas e engenheiros de dados; analistas de dados ganham menos em geral.
- A dispersão de remuneração **aumenta** com o nível de cargo.

### 3.3 Distribuição salarial por função × nível — Figura 26 (leitura aproximada do gráfico)

> Atenção: valores lidos do gráfico; algumas faixas pequenas podem estar agrupadas e somas podem não fechar exatamente 100%.

**Júnior**

| Faixa | Analista | Cientista | Engenheiro/ML |
|---|---|---|---|
| < R$ 2k | 19,6% | 15,6% | 8,6% |
| R$ 2k–4k | 39,7% | 14,1% | 34,3% |
| R$ 4k–6k | 28,1% | 23,4% | 32,9% |
| R$ 6k–8k | 8,0% | 15,6% | 14,3% |
| R$ 8k–12k | 4,0% | 29,7% | 7,1% |

**Pleno**

| Faixa | Analista | Cientista | Engenheiro/ML |
|---|---|---|---|
| < R$ 2k | — | — | — |
| R$ 2k–4k | 12,4% | 2,9% | 2,4% |
| R$ 4k–6k | 29,6% | 7,1% | 11,4% |
| R$ 6k–8k | 28,2% | 22,9% | 27,6% |
| R$ 8k–12k | 24,1% | 48,6% | 41,5% |
| R$ 12k–16k | 3,4% | 15,0% | 9,8% |
| > R$ 16k | 2,1% | 2,1% | 6,5% |

**Sênior**

| Faixa | Analista | Cientista | Engenheiro/ML |
|---|---|---|---|
| R$ 4k–6k | 5,4% | — | — |
| R$ 6k–8k | 19,8% | ~0,9% | ~0,7% |
| R$ 8k–12k | 44,2% | 24,5% | 25,6% |
| R$ 12k–16k | 15,7% | 32,0% | 27,4% |
| > R$ 16k | 12,4% | 40,1% | 43,9% |

### 3.4 Salário médio por interseccionalidade (R$/mês) — Figuras 33 e 34

**Média geral:**

| Grupo | Salário médio |
|---|---|
| Homem branco | R$ 12.373 |
| Homem pardo/preto | R$ 10.566 (−14,6% vs homem branco) |
| Mulher branca | R$ 11.056 (−10,6% vs homem branco) |
| Mulher parda/preta | R$ 9.217 (−25,5% vs homem branco; −16,6% vs mulher branca; −12,8% vs homem pardo/preto) |

**Média por nível de cargo (útil como âncora de mediana aproximada por nível):**

| Nível | Homem branco | Homem pardo/preto | Mulher branca | Mulher parda/preta |
|---|---|---|---|---|
| Júnior | R$ 4.364 | R$ 4.418 | R$ 3.580 | R$ 3.580 |
| Pleno | R$ 8.297 | R$ 7.540 | R$ 8.283 | R$ 7.476 |
| Sênior | R$ 13.947 | R$ 12.467 | R$ 12.364 | R$ 10.868 |
| Gestor | R$ 16.271 | R$ 15.107 | R$ 16.206 | R$ 15.793 |

Gaps por nível (mulheres pardas/pretas vs homens brancos): −18% a −19% no júnior; −9,9% no pleno; −22,1% no sênior; −2,9% em gestão.

### 3.5 Evolução histórica da remuneração — Figura 22

Distribuição de respondentes por faixa (R$/mês) ao longo dos anos:

| Faixa | 2019 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| < R$ 2k | 14,9% | 6,7% | 6,5% | 5,1% | 3,8% | 4,1% |
| R$ 2k–4k | 24,1% | 15,3% | 15,9% | 13,5% | 10,4% | 8,8% |
| R$ 4k–6k | 20,0% | 17,0% | 15,8% | 15,7% | 12,2% | 10,7% |
| R$ 6k–8k | 15,1% | 16,6% | 14,3% | 13,4% | 13,5% | 11,5% |
| R$ 8k–12k | 15,7% | 20,3% | 20,4% | 21,6% | 22,2% | 22,0% |
| R$ 12k–16k | 5,4% | 11,1% | 11,9% | 13,7% | 14,7% | 15,0% |
| > R$ 16k | 4,8% | 13,0% | 15,1% | 17,1% | 23,1% | 28,0% |

### 3.6 Remuneração × satisfação — Figura 24

| Faixa | Satisfeitos | Insatisfeitos |
|---|---|---|
| < R$ 2k | 3,2% | 6,2% |
| R$ 2k–4k | 6,6% | 13,9% |
| R$ 4k–6k | 8,8% | 14,8% |
| R$ 6k–8k | 11,1% | 12,3% |
| R$ 8k–12k | 22,2% | 21,4% |
| R$ 12k–16k | 15,4% | 14,1% |
| > R$ 16k | 32,8% | 17,2% |

- 48,2% dos satisfeitos ganham acima de R$ 12k/mês vs 31,3% dos insatisfeitos.
- Até R$ 4k/mês: 9,7% dos satisfeitos vs 20,1% dos insatisfeitos.

---

## 4. Senioridade: sinais objetivos (rubrica de apoio)

Dados úteis para o agente estimar senioridade a partir de anos de experiência.

### 4.1 Anos de experiência em DADOS por nível — Figura 7

| Nível | Padrão dominante |
|---|---|
| Júnior | 84,1% têm até 2 anos de experiência em dados (sem exp: 12,4%; <1 ano: 28,3%; 1–2 anos: 43,3%; 3–4 anos: 12,6%) |
| Pleno | 72,4% têm entre 1 e 4 anos (1–2 anos: 23,7%; 3–4 anos: 48,6%; 5–6 anos: 15,2%) |
| Sênior | 80,2% têm de 3 a 10 anos (3–4: 28,0%; 5–6: 33,2%; 7–10: 19,1%; >10: 9,1%) |
| Especialista/Staff | 28,1% têm mais de 10 anos (7–10: 27,8%; 5–6: 27,5%; 3–4: 12,5%) |
| Gestor | 34,3% têm mais de 10 anos (7–10: 18,9%; 5–6: 19,1%) |

Há muita dispersão em todos os níveis — empresas têm políticas próprias de nivelamento.

### 4.2 Experiência prévia em TI — Figura 6

- 54,1% dos profissionais de dados **não** têm experiência prévia em TI.
- Nos níveis especialista/gestão: 30,8% têm 4+ anos de TI prévia; 18,2% têm 10+ anos.
- Sem experiência prévia em TI por nível: Júnior 62,8%, Pleno 61,2%, Sênior 52,5%, Especialista 49,0%, Gestor 44,7%.

### 4.3 Formação por nível — Figuras 4 e 5

- 58% do total têm pós-graduação (55% na edição anterior). Júnior: 19,5% já têm pós. Especialista: 74,2%. Gestor: 77,1%.
- Escolaridade mínima graduação: 89,2% do total.
- Áreas de formação: TI/Computação 37,8%; Engenharias 20,5%; Ciência de Dados/IA 8,1% (formação específica em dados ainda é minoria).
- 73,1% vêm de exatas.

### 4.4 Perfil etário por nível — Figura 2

- Júnior: 66,1% entre 21–30 anos. Pleno: 52,5% entre 21–30. Sênior: 50,9% entre 31–40. Especialista: 55,7% entre 31–40. Gestor: 50,3% entre 31–40; só 16% dos gestores têm 21–30 anos (era 33,4% em 2021 — cargo amadurecendo).

---

## 5. Mercado e mobilidade (contexto para gap e roadmap)

### 5.1 Movimentação

- 51,3% fizeram entrevistas nos últimos 6 meses.
- Por nível — "foi aprovado e mudou de emprego": Júnior 5,3%, Pleno 11,5%, Sênior 14,2%, Especialista 17,1%, Gestor 10,8%.
- 46,6% não buscam ativamente mas estão abertos a propostas (constante entre níveis).
- Insatisfeitos: 68,2% buscam novas oportunidades (dentro e fora do país); júnior insatisfeito é o mais ativo (75,8%).

### 5.2 Critérios de escolha de empresa — Figura 14 (2025 vs 2024)

| Critério | 2025 | 2024 |
|---|---|---|
| Remuneração/Salário | 83,4% | 81,2% |
| Flexibilidade de trabalho remoto | 56,6% | 57,8% |
| Plano de carreira e crescimento | 32,5% | 31,7% |
| Oportunidade de aprendizado | 23,8% | 24,3% |
| Ambiente e clima de trabalho | 21,5% | 21,2% |
| Propósito | 15,8% | 16,4% |
| Maturidade tecnológica/dados da empresa | 10,9% | 12,9% |

### 5.3 Satisfação — Figuras 10 e 11

- Satisfação por nível: Júnior 63,4%, Pleno 66,1%, Sênior 69,8%, Especialista 75,1%, Gestor 72,4%.
- Motivos de insatisfação (2025): falta de crescimento/aprendizado 67,1%; salário abaixo do mercado 29,8%; falta de maturidade analítica 27,8%; quer outra área 19,8%; benefícios 17,4%; clima 12,0%; relação com líder 4,3%.

### 5.4 Setores e porte — Figuras 8 e 9

- Tecnologia/Digital: 24,9% dos profissionais (2025); Serviços Financeiros: 22,6%; juntos concentram 43,6%. Varejo 7,9%; Educação 3,9%; Saúde 4,0%; Setor público 2,9%; Telecom 2,1%; Outros 31,7%.
- Só 16,8% das empresas com até 100 funcionários não têm profissionais de dados (era 33,7% em 2023). 66,1% das empresas com 3.000+ funcionários têm 50+ profissionais de dados.
- Empresa mais admirada para trabalhar com dados: Google (12,4% das menções, 4º ano seguido).

---

## 6. Modalidade de trabalho

### 6.1 Modalidade atual por nível — Figura 15

| Nível | 100% presencial | 100% remoto | Híbrido fixo | Híbrido flexível |
|---|---|---|---|---|
| Júnior | 36,6% | 25,6% | 22,0% | 15,7% |
| Pleno | 22,7% | 39,8% | 19,1% | 18,4% |
| Sênior | 13,8% | 49,6% | 19,4% | 17,2% |
| Especialista/Staff | 9,0% | 51,3% | 18,6% | 21,1% |
| Gestor | 21,2% | 31,8% | 21,2% | 25,8% |

Total geral: 39,6% 100% remoto; 20,7% 100% presencial; 20,1% híbrido fixo.

### 6.2 Modalidade ideal por nível — Figura 16

| Nível | 100% presencial | 100% remoto | Híbrido fixo | Híbrido flexível |
|---|---|---|---|---|
| Júnior | 2,4% | 35,0% | 16,9% | 45,7% |
| Pleno | 1,7% | 44,2% | 11,8% | 42,3% |
| Sênior | 0,9% | 52,5% | 8,7% | 37,9% |
| Especialista/Staff | 1,2% | 53,0% | 7,8% | 38,0% |
| Gestor | 2,9% | 26,4% | 19,6% | 51,2% |

### 6.3 Preferência por função — Figura 17

| Função | 100% presencial | 100% remoto | Híbrido fixo | Híbrido flexível |
|---|---|---|---|---|
| Analista de Dados | 1,5% | 40,8% | 13,8% | 44,0% |
| Cientista de Dados | 0,7% | 51,4% | 6,6% | 41,2% |
| Engenheiro de Dados/ML | 1,2% | 60,2% | 6,7% | 31,9% |

### 6.4 Reação à volta ao 100% presencial — Figuras 20 e 21

- Geral: 71,6% procurariam outra oportunidade (híbrida ou remota).
- Sênior é o nível mais resistente: 82,3% procurariam outra empresa.
- Por função — aceitariam voltar ao presencial: Analistas de Negócios 37,9%; Analista de Dados/BI 28,1%; Cientista de Dados 16,4%; Engenheiro de Dados/ML 15,9% (era 9,9% em 2023).
- Migração de preferência (Figura 19): 43,7% dos que estão 100% presencial preferem híbrido flexível; 51,6% dos que estão em híbrido fixo preferem híbrido flexível; 73% dos que estão 100% remoto querem continuar 100% remoto.

### 6.5 Geografia (afirmações do texto)

- Sudeste concentra 62,8% dos profissionais; Sul 15,8%; 3,2% vivem fora do Brasil (destaque: Portugal 32,8%, Alemanha 9%, Canadá 7,4%, Espanha 7,4%).
- Centro-Oeste: 38,5% em 100% presencial. Sudeste: 17,3% presencial. Norte: maior % de 100% remoto (58,3%).

---

## 7. Perfil demográfico geral

- Gênero: 77,8% masculino; 22,2% demais gêneros. Mulheres são 21,8% dos profissionais (vs 51,5% da população brasileira).
- Gênero por nível (feminino): Júnior 28,3%; Pleno 22,4%; Sênior 20,6%; Especialista 20,3%; Gestor 18,4%.
- Idade: 81,6% entre 21 e 40 anos.
- Cor/raça: brancos 66,2% da amostra (43% da população); pardos 23,7% (45,3% da população); pretos 6,2% (10,2% da população). PcD: 3,3% da amostra (8,7% da população).
- Representatividade de pardos+pretos cai com senioridade: 37,5% no júnior → 26,2% especialista → 23,1% gestão.

### Experiência profissional afetada por diversidade — Figuras 29–31

- 61,9% das mulheres relatam experiência afetada pelo gênero (53,3% para gênero "Outro").
- Cor/raça: pretos 57,7%; pardos 22,6%; amarelos 19,8%; indígenas/outros 16,7%.
- PcD: 45,2% relatam impacto.
- Interseccionalidade: experiência prejudicada — homem branco 0,2%; homem pardo 21,7%; homem preto 53,7%; mulher branca 66,2%; mulher parda 71,6%; mulher preta 75,0%.
- Fatores mais citados (mulheres): atenção dada a ideias/opiniões 66,6%; velocidade de progressão 60,3%; oportunidade de progressão 57,8%.

---

## 8. IA Generativa

- 90% dizem que a empresa trabalha IA generativa (85,4% em 2024; 70,4% em 2023).
- 26,6% dizem ser a principal prioridade da empresa (24,1% em 2024).
- Prioridade por setor ("entre principais prioridades" + "principal prioridade"): Tecnologia/Digital 74,4%; Serviços Financeiros 71,3%; Educação 58,1%.
- Abordagem: 58,4% uso independente/descentralizado pelos colaboradores (63,6% em 2024 → tendência de centralização da governança); 41,6% direcionamento centralizado.
- Casos de uso: melhorar produtos externos 31,9%; produtos internos 30,0%; restrito a devs com copilots 38,2%.
- Motivos para NÃO usar (2025): dados da empresa não prontos 34,0%; falta de expertise/recursos 33,5%; falta de compreensão dos casos de uso 30,7%; segurança/privacidade 25,3%; ROI não comprovado 26,9%; alucinação 15,9%.
- Produtividade individual: 98% usam ferramentas de IA (93% em 2024; 80% em 2023). Empresa paga soluções para 42% (vs 20% na edição anterior). Distribuição 2025: empresa paga 41,8%; profissional paga 26,3%; usa gratuitas 29,9%; não usa 1,9%.

---

## 9. Contexto qualitativo relevante para a análise do agente

- **Remuneração é o critério nº 1 de mercado** (83,4%) — reforça o framing do produto: saber "quanto valho" é a pergunta central do profissional de dados brasileiro.
- **Falta de crescimento (67,1%) supera salário (29,8%) como motivo de insatisfação** — o roadmap de 90 dias e o gap para o próximo nível são tão importantes quanto a faixa em si.
- **Engenheiro de Dados/ML é a função mais bem paga e mais remota**; Analista de Dados é o piso salarial — migração analista → engenheiro/cientista é caminho comum de aumento de faixa.
- **Formação em Ciência de Dados/IA ainda é 8,1%** — a maioria migra de TI, engenharias e negócios; ausência de diploma específico não é penalidade.
- **Pós-graduação é norma nos níveis altos** (74–77% em especialista/gestão) — sinal relevante para gap de próximo nível.
- **IA generativa é habilidade de contexto obrigatória**: 98% já usam; empresas estão centralizando governança — experiência com IA aplicada e governança é diferencial crescente.

---

## 10. Notas para geração do `dados/salarios.json`

A pesquisa **não publica p25/mediana/p75 diretamente**. Recomendações:

1. **Derivar percentis por interpolação linear das faixas** (seções 3.1–3.3): acumular os percentuais por faixa e interpolar dentro da faixa onde caem 25%, 50% e 75% acumulados. Para a faixa aberta "> R$ 16k", assumir teto conservador (ex.: R$ 28k–30k) e sinalizar `confianca` menor.
2. **Usar as médias da Figura 34 como sanity check das medianas por nível**: Júnior ≈ R$ 3,6–4,4k; Pleno ≈ R$ 7,5–8,3k; Sênior ≈ R$ 10,9–13,9k; Gestor ≈ R$ 15,1–16,3k. (Médias > medianas é esperado em distribuições com cauda direita.)
3. **Recortes com dados diretos disponíveis**: cargo × nível existe para Analista, Cientista e Engenheiro/ML nos níveis Júnior, Pleno e Sênior (Figura 26). Para Staff/Especialista, só há distribuição agregada por nível (Figura 23) — usar como proxy e marcar `match_exato=False` quando o cargo pedido for staff de função específica.
4. **`n_respondentes`**: a pesquisa tem 3.200 respondentes no total; o relatório público não abre o n por recorte. Estimar proporcionalmente pela distribuição de funções/níveis ou usar `n` agregado com `confianca: "media"`.
5. **Campo `fonte`**: `"State of Data Brazil 2025-2026"`.
6. **Aviso obrigatório no output do agente**: valores são estimativas derivadas de faixas autodeclaradas; alta dispersão em todos os níveis; recortes por gênero/raça mostram gaps estruturais (seção 3.4) que o agente pode citar como contexto, nunca como prescrição de faixa.

### Caveats de leitura

- Tabelas marcadas como "leitura aproximada do gráfico" (Figura 26 e faixas pequenas das Figuras 23) foram extraídas visualmente do relatório; faixas com <2% podem estar agrupadas ou omitidas e somas podem não fechar 100%.
- Valores textuais do relatório (destacados como "leituras diretas") têm alta confiança.