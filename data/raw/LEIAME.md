# Dados originais (não versionados)

Baixe os três arquivos **"Agrupados por pessoa"** (2023, 2024 e 2025) na página de
Dados Abertos da PRF e salve nesta pasta com estes nomes:

```
data/raw/acidentes2023.zip
data/raw/acidentes2024.zip
data/raw/acidentes2025.zip
```

Página: <https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf>

Dicionário de dados: <https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dicionario-acidentes>

> Os ZIPs não ficam no repositório. Se você não quiser baixá-los, o script
> `src/preparar_dados.py` reconstrói o banco a partir do CSV já limpo em
> `data/processed/mg_envolvidos_2023_2025.csv.gz`.
