"""Configurações compartilhadas do projeto."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RAW = RAIZ / "data" / "raw"
PROCESSADO = RAIZ / "data" / "processed"
DB = RAIZ / "data" / "processed" / "acidentes_mg.db"
CSV_MG = PROCESSADO / "mg_envolvidos_2023_2025.csv.gz"
SQL_DIR = RAIZ / "sql"
RESULTADOS = RAIZ / "results"
FIGURAS = RAIZ / "figures"

ANOS = (2023, 2024, 2025)
UF = "MG"
# "Moto" neste projeto = motocicleta ou motoneta (scooter).
TIPOS_MOTO = ("Motocicleta", "Motoneta")
