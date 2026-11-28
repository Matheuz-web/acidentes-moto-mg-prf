"""Etapa 2 – Executa cada arquivo .sql de sql/ no banco SQLite e salva o resultado em results/*.csv."""
import sqlite3

import pandas as pd

from config import DB, RESULTADOS, SQL_DIR


def main():
    RESULTADOS.mkdir(exist_ok=True)
    with sqlite3.connect(DB) as con:
        for arquivo in sorted(SQL_DIR.glob("*.sql")):
            consulta = arquivo.read_text(encoding="utf-8")
            df = pd.read_sql_query(consulta, con)
            df.to_csv(RESULTADOS / f"{arquivo.stem}.csv", index=False)
            print(f"\n=== {arquivo.name} ({len(df)} linhas) ===")
            print(df.to_string(index=False))


if __name__ == "__main__":
    main()
