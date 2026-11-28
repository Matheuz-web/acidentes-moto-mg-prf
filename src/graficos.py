"""Etapa 3 – Gera os gráficos em figures/ a partir dos resultados das consultas (results/*.csv)."""
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

from config import FIGURAS, RESULTADOS

# Paleta: laranja = série principal, marrom escuro = destaque, cinza = contexto.
COR_PRINCIPAL, COR_DESTAQUE, CINZA = "#f08a3c", "#7a2e0e", "#c9c9c9"
TEXTO, TEXTO_2, GRADE = "#191919", "#666666", "#e6e6e6"
FONTE = "Fonte: PRF – Dados Abertos (acidentes 2023-2025, rodovias federais de MG)."

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": TEXTO,
    "axes.edgecolor": GRADE, "axes.labelcolor": TEXTO_2,
    "xtick.color": TEXTO_2, "ytick.color": TEXTO, "figure.dpi": 100,
})


def base(figsize=(10, 5.6), esquerda=0.06):
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(top=0.79, bottom=0.11, left=esquerda, right=0.97)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.tick_params(length=0)
    return fig, ax


def finalizar(fig, titulo, subtitulo, nome):
    titulo = textwrap.fill(titulo, 66)
    linhas = titulo.count("\n") + 1
    fig.text(0.04, 0.97, titulo, fontsize=14.5, fontweight="bold", ha="left", va="top", color=TEXTO, linespacing=1.25)
    y_sub = 0.97 - 0.062 * linhas - 0.012
    fig.text(0.04, y_sub, textwrap.fill(subtitulo, 105), fontsize=10.5, ha="left", va="top", color=TEXTO_2)
    fig.text(0.04, 0.015, FONTE, fontsize=8.5, ha="left", va="bottom", color=TEXTO_2)
    fig.savefig(FIGURAS / nome, dpi=160, facecolor="white")
    plt.close(fig)


def ler(nome):
    return pd.read_csv(RESULTADOS / f"{nome}.csv")


def fig01_por_ano():
    d = ler("01_visao_geral_por_ano")
    d["sem_moto"] = d["ocorrencias"] - d["ocorrencias_com_moto"]
    d[["ocorrencias", "ocorrencias_com_moto", "sem_moto"]] = d[["ocorrencias", "ocorrencias_com_moto", "sem_moto"]].astype(int)
    fig, ax = base((9, 5.6))
    x = np.arange(len(d))
    ax.bar(x, d["ocorrencias_com_moto"], width=0.5, color=COR_PRINCIPAL, label="Com moto")
    ax.bar(x, d["sem_moto"], width=0.5, bottom=d["ocorrencias_com_moto"], color=CINZA, label="Sem moto")
    for i, r in d.iterrows():
        ax.text(i, r["ocorrencias_com_moto"] / 2, f"{int(r['ocorrencias_com_moto']):,}".replace(",", ".") + f"\n({r['pct_ocorrencias_com_moto']:.1f}%)".replace(".", ","),
                ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
        ax.text(i, r["ocorrencias"] + 120, f"{int(r['ocorrencias']):,}".replace(",", "."), ha="center", va="bottom", color=TEXTO, fontsize=10.5)
    ax.set_xticks(x, d["ano"].astype(str))
    ax.set_yticks([])
    ax.set_ylim(0, d["ocorrencias"].max() * 1.12)
    ax.legend(frameon=False, loc="upper left", ncol=2, bbox_to_anchor=(0, 1.0))
    finalizar(fig, "Um em cada três acidentes nas rodovias federais de MG envolve moto",
              "Ocorrências por ano, com e sem moto; % = participação das motos no total do ano", "fig01_ocorrencias_por_ano.png")


def fig02_municipios():
    d = ler("05_top_municipios_moto").sort_values("ocorrencias_com_moto")
    media = ler("09_governador_valadares_vs_mg")
    total = media["ocorrencias"].sum()
    pct_mg = 100 * media["ocorrencias_com_moto"].sum() / total
    fig, ax = base((10, 6), esquerda=0.24)
    cores = [COR_DESTAQUE if m == "GOVERNADOR VALADARES" else COR_PRINCIPAL for m in d["municipio"]]
    acentos = {"Uberlandia": "Uberlândia", "Muriae": "Muriaé", "Manhuacu": "Manhuaçu",
               "Teofilo Otoni": "Teófilo Otoni", "Ribeirao Das Neves": "Ribeirão das Neves"}
    nomes = [acentos.get(m.title(), m.title()) for m in d["municipio"]]
    ax.barh(nomes, d["pct_com_moto"], height=0.55, color=cores)
    ax.axvline(pct_mg, color=TEXTO_2, lw=1, ls=(0, (4, 3)))
    ax.text(pct_mg + 0.6, -0.9, f"Média de MG: {pct_mg:.1f}%".replace(".", ","), color=TEXTO_2, fontsize=9.5, va="center")
    for y, (p, n) in enumerate(zip(d["pct_com_moto"], d["ocorrencias_com_moto"])):
        ax.text(p + 0.8, y, f"{p:.1f}%".replace(".", ",") + f"  ({n} ocorrências com moto)", va="center", fontsize=9.5, color=TEXTO)
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.set_ylim(-1.3, len(d) - 0.5)
    finalizar(fig, "Em Governador Valadares, 64% dos acidentes nas rodovias federais envolvem moto, quase o dobro da média de MG",
              "% das ocorrências que envolvem moto, nos 10 municípios com mais ocorrências com moto", "fig02_municipios_pct_moto.png")


def fig03_heatmap():
    d = ler("06_dia_semana_e_faixa_horaria_moto")
    d["faixa"] = d["faixa_horaria"].str.slice(2)
    ordem_dias = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
    ordem_faixas = ["Madrugada (0h-5h)", "Manhã (6h-11h)", "Tarde (12h-17h)", "Noite (18h-23h)"]
    p = d.pivot(index="dia_semana", columns="faixa", values="ocorrencias_com_moto").loc[ordem_dias, ordem_faixas]
    cmap = LinearSegmentedColormap.from_list("laranja", ["#fdebd9", "#f5a15a", "#a8420f"])
    fig, ax = base((9.5, 5.8))
    ax.imshow(p.values, cmap=cmap, aspect="auto")
    ax.set_xticks(range(len(ordem_faixas)), ordem_faixas)
    ax.set_yticks(range(len(ordem_dias)), [x.replace("-feira", "").capitalize() for x in ordem_dias])
    ax.xaxis.tick_top()
    for i in range(p.shape[0]):
        for j in range(p.shape[1]):
            v = p.values[i, j]
            ax.text(j, i, str(v), ha="center", va="center", fontsize=10.5,
                    color="white" if v > p.values.max() * 0.55 else TEXTO)
    for lado in ax.spines.values():
        lado.set_visible(False)
    fig.subplots_adjust(top=0.74, bottom=0.10, left=0.14, right=0.97)
    finalizar(fig, "Domingo e sexta-feira à tarde são os picos de acidentes com moto",
              "Nº de ocorrências com moto por dia da semana e faixa horária (soma 2023-2025)", "fig03_dia_e_horario.png")


def fig04_tipo_acidente():
    d = ler("07_letalidade_por_tipo_acidente_moto").sort_values("mortos_por_100_ocorrencias")
    fig, ax = base((10, 6), esquerda=0.27)
    cores = [COR_DESTAQUE if t == "Colisão frontal" else COR_PRINCIPAL for t in d["tipo_acidente"]]
    ax.barh(d["tipo_acidente"], d["mortos_por_100_ocorrencias"], height=0.55, color=cores)
    for y, (v, n, m) in enumerate(zip(d["mortos_por_100_ocorrencias"], d["ocorrencias"], d["mortos"])):
        ax.text(v + 0.5, y, f"{v:.1f}".replace(".", ",") + f"  ({m} mortos em {n} ocorrências)", va="center", fontsize=9.5)
    ax.set_xlim(0, 62)
    ax.set_xticks([])
    finalizar(fig, "Colisão frontal é o tipo de acidente mais letal para quem está de moto",
              "Mortos por 100 ocorrências com moto, por tipo de acidente (tipos com ao menos 100 ocorrências)", "fig04_letalidade_tipo_acidente.png")


def fig05_gravidade_veiculo():
    d = ler("14_gravidade_por_tipo_de_envolvido").sort_values("pct_grave_ou_obito")
    fig, ax = base((10, 6), esquerda=0.28)
    cores = [COR_DESTAQUE if g.startswith("Moto") else COR_PRINCIPAL for g in d["grupo"]]
    ax.barh(d["grupo"], d["pct_grave_ou_obito"], height=0.55, color=cores)
    for y, (v, n) in enumerate(zip(d["pct_grave_ou_obito"], d["pessoas"])):
        ax.text(v + 0.5, y, f"{v:.1f}%".replace(".", ",") + f"  ({n:,} pessoas)".replace(",", "."), va="center", fontsize=9.5)
    ax.set_xlim(0, d["pct_grave_ou_obito"].max() * 1.45)
    ax.set_xticks([])
    finalizar(fig, "31% das pessoas de moto envolvidas em acidentes têm lesão grave ou morrem, atrás só de pedestres e ciclistas",
              "% das pessoas envolvidas com lesão grave ou óbito, por tipo de veículo (só quem teve estado físico registrado)", "fig05_gravidade_por_veiculo.png")


def fig06_trechos_gv():
    d = ler("12_trechos_criticos_governador_valadares").sort_values("km_inicio")
    fig, ax = base((10, 5.8))
    fig.subplots_adjust(bottom=0.17)
    ax.bar(d["km_inicio"].astype(str), d["ocorrencias_com_moto"], width=0.55, color=COR_PRINCIPAL)
    for i, v in enumerate(d["ocorrencias_com_moto"]):
        ax.text(i, v + 1, str(v), ha="center", va="bottom", fontsize=10)
    ax.set_xlabel("Quilômetro (início do trecho de 1 km) – BR-116")
    ax.set_yticks([])
    ax.set_ylim(0, d["ocorrencias_com_moto"].max() * 1.15)
    finalizar(fig, "Os km 412 a 415 da BR-116 concentram os acidentes com moto em Governador Valadares",
              "Ocorrências com moto por trecho de 1 km, os 10 trechos mais frequentes (2023-2025)", "fig06_trechos_governador_valadares.png")


if __name__ == "__main__":
    FIGURAS.mkdir(exist_ok=True)
    for f in (fig01_por_ano, fig02_municipios, fig03_heatmap, fig04_tipo_acidente, fig05_gravidade_veiculo, fig06_trechos_gv):
        f()
        print("ok", f.__name__)
