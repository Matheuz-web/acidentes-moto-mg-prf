# Acidentes com moto nas rodovias federais de Minas Gerais (2023–2025)

Análise de dados reais e abertos da **Polícia Rodoviária Federal (PRF)** com **Python e SQL**, respondendo:

> **Onde, quando e em que condições os acidentes com moto são mais graves nas rodovias federais de MG? Como Governador Valadares se compara ao resto do estado?**

Análise completa, com gráficos e tabelas: [`notebooks/analise_acidentes_moto_mg.ipynb`](notebooks/analise_acidentes_moto_mg.ipynb)

## Principais achados

| | |
|---|---|
| **27.883** ocorrências e **2.285** mortos (2023–2025) | motos em **9.411** ocorrências (**33,8%**) |
| **31,0%** das pessoas de moto envolvidas têm lesão grave ou morrem | contra **12,1%** de quem está de automóvel |
| Governador Valadares: **64,0%** das ocorrências envolvem moto | contra **32,9%** no resto de MG |
| BR-116, **km 412 a 415**: 204 ocorrências com moto | **44%** das 466 de Governador Valadares |
| Colisão frontal: **34,5** mortos por 100 ocorrências com moto | média geral: 5,7 |
| À noite: **8,6** mortos por 100 ocorrências com moto | de dia: 4,2 |

![Ocorrências por ano](figures/fig01_ocorrencias_por_ano.png)
![Governador Valadares vs. outros municípios](figures/fig02_municipios_pct_moto.png)
![Gravidade por tipo de veículo](figures/fig05_gravidade_por_veiculo.png)
![Trechos críticos em Governador Valadares](figures/fig06_trechos_governador_valadares.png)

## Como o projeto está organizado

```
├── notebooks/analise_acidentes_moto_mg.ipynb   # análise narrada, com resultados
├── sql/                                        # 14 consultas SQL (JOIN, GROUP BY, HAVING, CTE, RANK)
├── src/
│   ├── preparar_dados.py                       # leitura, limpeza e carga no SQLite
│   ├── executar_consultas.py                   # roda sql/*.sql e salva results/*.csv
│   ├── graficos.py                             # gera figures/*.png
│   └── config.py
├── data/raw/LEIAME.md                          # onde baixar os dados originais
├── data/processed/mg_envolvidos_2023_2025.csv.gz   # dados limpos (só MG)
├── results/                                    # resultado de cada consulta (CSV)
└── figures/                                    # gráficos
```

## Como reproduzir

```bash
pip install -r requirements.txt

# 1) Baixe os ZIPs da PRF (veja data/raw/LEIAME.md) – ou pule: o CSV limpo já está no repositório
python src/preparar_dados.py       # limpa os dados e cria data/processed/acidentes_mg.db
python src/executar_consultas.py   # executa as 14 consultas SQL
python src/graficos.py             # gera os gráficos
jupyter notebook notebooks/analise_acidentes_moto_mg.ipynb
```

## Dados e limpeza

- **Fonte:** [Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf), acidentes agrupados por pessoa, 2023–2025 (574.438 linhas no Brasil; 78.063 em MG).
- **Principais tratamentos:** separador `;` e vírgula decimal; erro de digitação em nome de coluna; `id` em notação científica em 3 linhas; "Não informado" convertido em nulo; idades inválidas (0 ou acima de 100) tratadas como nulas. A lista completa está na seção 2 do notebook.
- **Definição de moto:** motocicleta ou motoneta.
- **Modelo no banco:** `ocorrencias` (1 linha por acidente) e `envolvidos` (1 linha por pessoa/veículo), ligadas por `id`.

## Limitações

- Cobre **apenas rodovias federais**; ruas urbanas e rodovias estaduais ficam de fora.
- São **contagens, não taxas**: não há dados de frota ou fluxo de veículos, então não dá para medir risco por quilômetro rodado.
- Há campos "não informado" e possível subnotificação.

## Sobre

Projeto de portfólio de **Matheus Henrique de Souza Ferreira**, estudante de Sistemas de Informação na UNIVALE (Governador Valadares, MG), em busca de estágio na área de dados.

O tema é relevante para a região: a BR-116 e a BR-381 cortam Governador Valadares.

Contato: [LinkedIn](https://www.linkedin.com/in/matheus-souza-373310382) · [GitHub](https://github.com/Matheuz-web)

## Licença

Código sob licença MIT. Dados: PRF, dados abertos; ao reutilizar, credite a fonte.
