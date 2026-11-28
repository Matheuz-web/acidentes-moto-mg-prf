"""Etapa 1 – Leitura, limpeza e carga no SQLite.

Fonte: Dados Abertos da PRF (acidentes agrupados por pessoa), 2023-2025.
Os ZIPs originais devem estar em data/raw/ (veja data/raw/LEIAME.md).

Saídas:
  data/processed/mg_envolvidos_2023_2025.csv.gz  (dados limpos, só MG)
  data/processed/acidentes_mg.db                 (SQLite: ocorrencias + envolvidos)
"""
import sqlite3
import zipfile

import numpy as np
import pandas as pd

from config import ANOS, CSV_MG, DB, PROCESSADO, RAW, TIPOS_MOTO, UF


def ler_ano(ano: int) -> pd.DataFrame:
    """Lê o CSV de um ano. O arquivo usa ';' como separador, vírgula decimal e latin-1."""
    caminho = RAW / f"acidentes{ano}.zip"
    with zipfile.ZipFile(caminho) as z:
        with z.open(z.namelist()[0]) as f:
            df = pd.read_csv(
                f, sep=";", encoding="latin-1", decimal=",",
                dtype={"id": "string"}, low_memory=False,
            )
    df["ano_arquivo"] = ano
    return df


def limpar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1) Nome de coluna com erro de digitação na fonte.
    df = df.rename(columns={"condicao_metereologica": "condicao_meteorologica"})

    # 2) Tipos básicos.
    # Alguns ids vêm em notação científica no CSV (ex.: "6e+05" = 600000).
    df["id"] = pd.to_numeric(df["id"]).astype("int64")
    df["data"] = pd.to_datetime(df.pop("data_inversa"), format="%Y-%m-%d")
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df["hora"] = df["horario"].str.slice(0, 2).astype("int64")

    # 3) Textos: remove espaços e padroniza valores de "não informado" como nulo.
    texto = df.select_dtypes(include=["object", "string"]).columns
    for c in texto:
        df[c] = df[c].str.strip()
    for c in ["sexo", "estado_fisico", "marca", "condicao_meteorologica"]:
        df[c] = df[c].replace(
            {"Não Informado": np.nan, "Ignorado": np.nan,
             "Não Informado/Não Informado": np.nan}
        )
    df["classificacao_acidente"] = df["classificacao_acidente"].fillna("Não informado")

    # 4) Valores impossíveis viram nulos (idade fora de 1-100; ano de fabricação 0 ou futuro).
    df.loc[~df["idade"].between(1, 100), "idade"] = np.nan
    df.loc[~df["ano_fabricacao_veiculo"].between(1950, 2026), "ano_fabricacao_veiculo"] = np.nan

    # 5) Linhas com pesid == 0 são veículos sem pessoa registrada (não há dado de envolvido).
    df["tem_pessoa"] = (df["pesid"] != 0).astype("int8")

    # 6) Variável derivada: veículo é moto?
    df["eh_moto"] = df["tipo_veiculo"].isin(TIPOS_MOTO).astype("int8")

    return df


def montar_tabelas(mg: pd.DataFrame):
    """Separa em duas tabelas: ocorrencias (1 linha por acidente) e envolvidos (1 por linha da fonte)."""
    cols_oc = [
        "id", "data", "ano", "mes", "dia_semana", "hora", "uf", "br", "km", "municipio",
        "causa_acidente", "tipo_acidente", "classificacao_acidente", "fase_dia",
        "sentido_via", "condicao_meteorologica", "tipo_pista", "tracado_via", "uso_solo",
        "latitude", "longitude",
    ]
    # Confere que os atributos da ocorrência são iguais em todas as linhas do mesmo id.
    inconsistentes = [c for c in cols_oc[1:] if (mg.groupby("id")[c].nunique(dropna=False) > 1).any()]
    assert not inconsistentes, f"Atributos inconsistentes dentro da mesma ocorrência: {inconsistentes}"

    oc = mg[cols_oc].drop_duplicates("id").copy()
    oc["data"] = oc["data"].dt.strftime("%Y-%m-%d")
    # Flag de ocorrência com moto e contagens, calculadas a partir dos envolvidos.
    agg = mg.groupby("id").agg(
        envolve_moto=("eh_moto", "max"),
        n_veiculos=("id_veiculo", "nunique"),
        n_mortos=("mortos", "sum"),
    )
    oc = oc.merge(agg, left_on="id", right_index=True, how="left")

    env = mg[[
        "pesid", "id", "id_veiculo", "tipo_veiculo", "eh_moto", "marca",
        "ano_fabricacao_veiculo", "tipo_envolvido", "estado_fisico", "idade", "sexo",
        "ilesos", "feridos_leves", "feridos_graves", "mortos", "tem_pessoa",
    ]].copy()
    env.insert(0, "envolvido_id", np.arange(1, len(env) + 1))
    return oc, env


def main():
    PROCESSADO.mkdir(parents=True, exist_ok=True)
    zips_ok = all((RAW / f"acidentes{a}.zip").exists() for a in ANOS)

    if zips_ok:
        bruto = pd.concat([ler_ano(a) for a in ANOS], ignore_index=True)
        print(f"Linhas lidas (Brasil, {ANOS[0]}-{ANOS[-1]}): {len(bruto):,}")
        limpo = limpar(bruto)
        mg = limpo[limpo["uf"] == UF].copy()
        mg.to_csv(CSV_MG, index=False, compression="gzip")
    elif CSV_MG.exists():
        # Sem os ZIPs originais: reconstrói o banco a partir do CSV já limpo (versionado no repositório).
        print("ZIPs não encontrados em data/raw/ – usando o CSV limpo de data/processed/.")
        mg = pd.read_csv(CSV_MG, parse_dates=["data"])
    else:
        raise SystemExit("Baixe os ZIPs da PRF para data/raw/ (veja data/raw/LEIAME.md).")
    print(f"Linhas de {UF}: {len(mg):,} | ocorrências: {mg['id'].nunique():,}")

    oc, env = montar_tabelas(mg)
    if DB.exists():
        DB.unlink()
    with sqlite3.connect(DB) as con:
        oc.to_sql("ocorrencias", con, index=False)
        env.to_sql("envolvidos", con, index=False)
        con.execute("CREATE UNIQUE INDEX idx_oc_id ON ocorrencias(id)")
        con.execute("CREATE INDEX idx_env_id ON envolvidos(id)")
        con.execute("CREATE INDEX idx_oc_mun ON ocorrencias(municipio)")
    print(f"Banco criado: {DB.name} | ocorrencias={len(oc):,} envolvidos={len(env):,}")


if __name__ == "__main__":
    main()
