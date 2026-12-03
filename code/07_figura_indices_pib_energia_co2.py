"""Figura: PIB real, energia primaria e CO2 em indice (1970 = 100), seis entidades.

Le apenas arquivos locais:
- data/worldbank_pib_constante_2026-12-03.csv (script 06): PIB, US$ de 2015
- data/worldbank_pib_co2_2026-12-01.csv (script 02): CO2 excluindo LULUCF
- data/owid-energy-data_2026-11-30.csv: energia primaria (Energy Institute via OWID)

Um so eixo por painel, as tres series no mesmo indice: sem eixo duplo, porque
a escala de cada eixo duplo e arbitraria e pode fabricar ou esconder correlacao.

Uso, a partir da raiz do repositorio:
    python code/07_figura_indices_pib_energia_co2.py
Gera paper/indices_pib_energia_co2.pdf e .png.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ANO0, ANO1 = 1970, 2024
ENTIDADES = [  # (codigo WB, nome no grafico, nome no OWID)
    ("WLD", "Mundo", "World"),
    ("CHN", "China", "China"),
    ("BRA", "Brasil", "Brazil"),
    ("JPN", "Japão", "Japan"),
    ("SWE", "Suécia", "Sweden"),
    ("ISL", "Islândia", "Iceland"),
]
# Ordem fixa da paleta categorica (azul, laranja, verde-agua); validada para os tres pares.
SERIES = [
    ("pib", "PIB real", "#257de0"),
    ("energia", "Energia primária", "#f47230"),
    ("co2", "CO$_2$", "#00b894"),
]
TINTA = "#191919"
TINTA2 = "#666666"
GRADE = "#e6e6e6"


def carregar():
    pib = pd.read_csv("data/worldbank_pib_constante_2026-12-03.csv")
    co2 = pd.read_csv("data/worldbank_pib_co2_2026-12-01.csv")
    en = pd.read_csv("data/owid-energy-data_2026-11-30.csv",
                     usecols=["country", "year", "primary_energy_consumption"])
    tabelas = {}
    for cod, nome, owid in ENTIDADES:
        a = pib[pib.country_code == cod].set_index("year")["gdp_constant_2015_usd"]
        b = en[en.country == owid].set_index("year")["primary_energy_consumption"]
        c = co2[co2.country_code == cod].set_index("year")["co2_mt_co2e"]
        t = pd.DataFrame({"pib": a, "energia": b, "co2": c}).loc[ANO0:ANO1].dropna()
        assert t.index.min() == ANO0, (nome, t.index.min())
        tabelas[nome] = 100 * t / t.loc[ANO0]
    return tabelas


def rotulos_sem_colisao(ys, dist):
    """Afasta verticalmente rotulos de fim de linha que ficariam sobrepostos."""
    ordem = sorted(range(len(ys)), key=lambda i: ys[i])
    pos = [ys[i] for i in ordem]
    for k in range(1, len(pos)):
        if pos[k] - pos[k - 1] < dist:
            pos[k] = pos[k - 1] + dist
    saida = [0.0] * len(ys)
    for k, i in enumerate(ordem):
        saida[i] = pos[k]
    return saida


def main():
    tabelas = carregar()
    plt.rcParams.update({"font.size": 7.5, "font.family": "DejaVu Sans"})
    fig, eixos = plt.subplots(2, 3, figsize=(6.6, 4.7), constrained_layout=True)
    for ax, (_, nome, _) in zip(eixos.flat, ENTIDADES):
        t = tabelas[nome]
        ax.axhline(100, color="#b5b5b5", lw=0.8, ls=(0, (3, 2)), zorder=1)
        for chave, _, cor in SERIES:
            ax.plot(t.index, t[chave], color=cor, lw=1.6, zorder=3, solid_capstyle="round")
        topo = max(t.max())
        ax.set_ylim(0, topo * 1.12)
        ax.set_xlim(ANO0, ANO1 + 13)
        ax.set_xticks([1970, 1990, 2010, 2024])
        ax.grid(axis="y", color=GRADE, lw=0.6)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
        for lado in ("left", "bottom"):
            ax.spines[lado].set_color("#bdbdbd")
        ax.tick_params(colors=TINTA2, length=2.5, width=0.6)
        ax.set_title(nome, color=TINTA, fontsize=8.5, fontweight="bold", loc="left")
        finais = [t[ch].iloc[-1] for ch, _, _ in SERIES]
        ys = rotulos_sem_colisao(finais, dist=topo * 0.11)
        for (ch, rot, cor), yf, yr in zip(SERIES, finais, ys):
            ax.plot([ANO1], [yf], "o", ms=3.2, color=cor, zorder=4)
            ax.annotate(f"{yf:,.0f}".replace(",", "."), xy=(ANO1, yf), xytext=(ANO1 + 1.5, yr),
                        va="center", ha="left", fontsize=7, color=TINTA,
                        arrowprops=dict(arrowstyle="-", color="#9e9e9e", lw=0.5,
                                        shrinkA=0, shrinkB=2) if abs(yr - yf) > topo * 0.02 else None)
    for ax in eixos[:, 0]:
        ax.set_ylabel("Índice (1970 = 100)", color=TINTA2)
    alcas = [plt.Line2D([0], [0], color=cor, lw=2) for _, _, cor in SERIES]
    fig.legend(alcas, [rot for _, rot, _ in SERIES], loc="outside upper center", ncol=3,
               frameon=False, fontsize=8, labelcolor=TINTA)
    os.makedirs("paper", exist_ok=True)
    fig.savefig("paper/indices_pib_energia_co2.pdf")
    fig.savefig("paper/indices_pib_energia_co2.png", dpi=300)
    for nome, t in tabelas.items():
        print(nome, {k: round(v) for k, v in t.iloc[-1].items()}, "ano final", t.index[-1])


if __name__ == "__main__":
    main()
