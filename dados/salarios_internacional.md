# Fonte dos dados internacionais — aijobs.net Global AI/ML Salary Index

`dados/salarios_internacional.json` é gerado **na build, não em runtime**, a partir do
dataset público do aijobs.net (antigo ai-jobs.net) — mesmo princípio do
`state_of_data.md` → `salarios.json`. Nova atualização = rebaixar o CSV e regerar o JSON.

## A fonte

- **Dataset:** aijobs.net Global AI, ML, Data Science Salary Index — salários
  autodeclarados de vagas globais de dados/IA, coletados via survey em
  [aijobs.net/salaries](https://aijobs.net/salaries/).
- **Espelho oficial:** [github.com/foorilla/ai-jobs-net-salaries](https://github.com/foorilla/ai-jobs-net-salaries)
  (`salaries.csv`, snapshot semanal; ~151 mil registros de 2021 a 2025).
- **Licença:** CC0 (domínio público).

## Derivação (feita na build)

Filtros aplicados sobre o `salaries.csv`:

1. `work_year = 2025` (ano mais recente completo);
2. `employment_type = FT` (tempo integral);
3. `job_title` ∈ {Data Analyst, Data Scientist, Data Engineer} → mapeados para os
   três cargos canônicos do produto;
4. `experience_level` mapeado para a senioridade do produto:
   EN → junior · MI → pleno · SE → senior · **EX → staff**.

Percentis (p25/mediana/p75) calculados sobre `salary_in_usd` (valor anual, já
normalizado em dólar pela própria fonte) por recorte cargo × senioridade, com
`quantiles(n=4)` da stdlib do Python. `n_respondentes` é o tamanho de cada recorte
(de 58 a 4.720 registros).

## Ressalvas conhecidas

- **EX ≈ staff é aproximação declarada:** na fonte, EX é "Executive-level/Director",
  não trilha IC. É o melhor proxy disponível para o topo da tabela.
- **"Global" tem viés dos respondentes da plataforma** (maioria EUA/Europa); a mediana
  reflete vagas pagas em dólar, não a média mundial.
- **Anomalia real dos dados:** Analista de Dados staff (n=58) tem mediana ≈ senior;
  mantido como está — o produto não maquia a fonte.
- **Cotação congelada na build:** `cotacao_usd_brl` e `data_cotacao` ficam no JSON
  (fonte: AwesomeAPI/economia, cotação comercial). A conversão para R$/mês é feita
  pela tool, nunca pelo modelo. Atualizar a cotação = editar o JSON e regerar nada.
