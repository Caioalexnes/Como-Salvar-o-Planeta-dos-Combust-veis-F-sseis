"""Figura: quantos bois seriam precisos para a pecuaria, sozinha, aquecer o planeta.

Nao baixa dados: usa apenas os numeros citados no ensaio, por escala linear.
- aquecimento direto da pecuaria (metano e oxido nitroso): 19% de 0,81 C em 2010,
  cerca de 0,15 C (Reisinger e Clark, 2018)
- biomassa consumida pelos animais de criacao em 2000: 4,7 bilhoes de t; area da
  pecuaria: 30% da superficie livre de gelo (Herrero et al., 2013)
- 35 Gt de biomassa correspondem a cerca de 16 Gt de carbono, como no texto
- producao primaria liquida terrestre: 56,4 Gt de carbono por ano (Field et al., 1998)
- apropriacao humana da producao vegetal terrestre: 15,6 Gt de carbono por ano
  (Haberl et al., 2007)
- metano como fracao da energia ingerida: 6,5% a pasto e 3% confinado (IPCC, 2006),
  de modo que o rebanho confinado come 6,5/3 vezes mais para arrotar o mesmo metano

Dois paineis com o mesmo eixo horizontal, sem eixo duplo. Area hachurada = impossivel.

Uso, a partir da raiz do repositorio:
    python code/10_figura_rebanho_aquecimento.py
Gera paper/rebanho_aquecimento.pdf e .png.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.ticker
import matplotlib.pyplot as plt
import numpy as np

DT_HOJE = 0.19 * 0.81  # C por rebanho atual
EXTRA = 1.0  # C a mais
BIOMASSA_HOJE = 4.7  # bilhoes de t por ano
C_POR_BIOMASSA = 16 / 35
NPP = 56.4  # Gt de carbono por ano
HANPP = 15.6  # Gt de carbono por ano
AREA_HOJE = 30.0  # % da terra livre de gelo
CONFINADO = 6.5 / 3.0
XMAX = 10.0

AZUL, LARANJA, VERDE = "#257de0", "#f47230", "#00b894"
TINTA, TINTA2, GRADE = "#191919", "#666666", "#e6e6e6"
CINZA_IMP = "#9a9a9a"


def br(v, casas=1):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def estilo(ax):
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bdbdbd")
    ax.tick_params(colors=TINTA2, length=2.5, width=0.6)


def main():
    plt.rcParams.update({"font.size": 7.5, "font.family": "DejaVu Sans", "hatch.linewidth": 0.4})
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.0), sharex=True, constrained_layout=True)
    m = np.linspace(0, XMAX, 400)
    m_mais1 = 1 + EXTRA / DT_HOJE  # rebanho do +1 C
    m_dobro = (DT_HOJE + EXTRA) / (2 * DT_HOJE)  # se a conta errasse pela metade
    m_terra = 100 / AREA_HOJE  # rebanho a pasto ocupa toda a terra sem gelo
    npp_hoje = 100 * BIOMASSA_HOJE * C_POR_BIOMASSA / NPP
    alvo = DT_HOJE + EXTRA

    # ---- painel A: aquecimento
    T1 = 1.6
    a.set_xlim(0, XMAX)
    a.set_ylim(0, T1)
    a.fill_between([m_terra, XMAX], 0, T1, facecolor="#f3f3f3", edgecolor=CINZA_IMP,
                   hatch="////", lw=0, zorder=0)
    a.axvline(m_terra, color="#7a7a7a", lw=0.9, zorder=2)
    a.plot(m, DT_HOJE * m, color=AZUL, lw=2, zorder=4)
    a.plot(m, 2 * DT_HOJE * m, color=LARANJA, lw=1.4, ls=(0, (5, 2)), zorder=4)
    a.axhline(alvo, color="#444444", lw=0.8, ls=(0, (4, 2)), zorder=3)
    a.text(0.15, alvo + 0.03, f"{br(alvo, 2)} °C: o atual mais 1 °C", ha="left", va="bottom",
           fontsize=7, color=TINTA, zorder=6)
    a.plot([1], [DT_HOJE], "o", ms=3.5, color=AZUL, zorder=5)
    a.annotate(f"rebanho atual: {br(DT_HOJE, 2)} °C", xy=(1, DT_HOJE), xytext=(1.3, 0.07),
               fontsize=7, color=TINTA, ha="left", va="center",
               arrowprops=dict(arrowstyle="-", color="#9e9e9e", lw=0.6, shrinkA=0, shrinkB=2))
    for x0, cor in ((m_mais1, AZUL), (m_dobro, LARANJA)):
        a.plot([x0], [alvo], "o", ms=3.5, color=cor, zorder=5)
    a.text(m_mais1 + 0.12, alvo - 0.05, f"{br(m_mais1, 1)} vezes o\nrebanho atual", ha="left", va="top",
           fontsize=7, color=TINTA, zorder=6, bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
    a.text(3.0, 0.98, "se a conta errasse pela\nmetade: o dobro por animal", ha="right", va="center",
           fontsize=7, color=TINTA, zorder=6, bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
    a.text(5.6, DT_HOJE * 5.6 - 0.07, "conta linear", ha="left", va="top", fontsize=7, color=TINTA, zorder=6,
           bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
    a.text((m_terra + XMAX) / 2 + 0.6, 0.30, "Impossível a pasto:\no rebanho não cabe\nna terra sem gelo",
           ha="center", va="center", fontsize=7, color=TINTA, zorder=6,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
    a.set_ylabel("Aquecimento direto da pecuária (°C)", color=TINTA2)
    a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: br(v, 1)))
    a.grid(axis="y", color=GRADE, lw=0.6, zorder=0)
    estilo(a)

    # ---- painel B: quanto do planeta
    Y1 = 260
    b.set_ylim(0, Y1)
    b.fill_between([0, XMAX], 100, Y1, facecolor="#f3f3f3", edgecolor=CINZA_IMP, hatch="////", lw=0, zorder=0)
    b.axhline(100, color="#7a7a7a", lw=0.9, zorder=2)
    b.axvline(m_terra, color="#7a7a7a", lw=0.9, zorder=2)
    series = [(AREA_HOJE * m, LARANJA, "-", 2.0), (npp_hoje * m, AZUL, "-", 2.0),
              (npp_hoje * CONFINADO * m, AZUL, (0, (5, 2)), 1.4)]
    for y, cor, ls, lw in series:
        b.plot(m, y, color=cor, lw=lw, ls=ls, zorder=4)
    caixa = dict(boxstyle="square,pad=0.15", fc="white", ec="none")
    b.text(XMAX - 0.1, 104, "100%: todo o planeta", ha="right", va="bottom", fontsize=7, color=TINTA, zorder=6,
           bbox=caixa)
    b.text(m_terra / 2, 180, "Impossível:\no rebanho precisaria\nde mais do que existe",
           ha="center", va="center", fontsize=7, color=TINTA, zorder=6,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
    b.text(2.12, 75, "terra ocupada", ha="right", va="center", fontsize=7, color=TINTA, zorder=6, bbox=caixa)
    b.text(5.0, npp_hoje * CONFINADO * 5.0 + 8, "comida, confinado", ha="center", va="bottom", fontsize=7,
           color=TINTA, zorder=6, bbox=caixa)
    b.text(5.0, npp_hoje * 5.0 + 5, "comida, a pasto", ha="center", va="bottom", fontsize=7,
           color=TINTA, zorder=6, bbox=caixa)
    v_past, v_conf, v_area = npp_hoje * m_mais1, npp_hoje * CONFINADO * m_mais1, AREA_HOJE * m_mais1
    b.text(m_mais1 - 0.12, v_conf + 3, f"{br(v_conf, 0)}%", ha="right", va="bottom", fontsize=7, color=TINTA, zorder=6)
    b.annotate(f"{br(v_past, 0)}%: mais do que a\nhumanidade tira hoje ({br(100 * HANPP / NPP, 0)}%)",
               xy=(m_mais1, v_past), xytext=(XMAX - 0.05, 24), ha="right", va="top", fontsize=7, color=TINTA,
               zorder=6, arrowprops=dict(arrowstyle="-", color="#9e9e9e", lw=0.6, shrinkA=0, shrinkB=2))
    for y in (v_past, v_conf):
        b.plot([m_mais1], [y], "o", ms=3.5, color=AZUL, zorder=5)
    b.set_ylabel("Fração do planeta usada pelo rebanho (%)", color=TINTA2)
    b.set_xlabel("Rebanho mundial (múltiplos do atual)", color=TINTA2)
    b.grid(axis="y", color=GRADE, lw=0.6, zorder=0)
    estilo(b)

    for ax in (a, b):
        ax.axvline(m_mais1, color="#7a7a7a", lw=0.8, ls=(0, (1, 2)), zorder=2)
    a.set_title("a. Aquecimento", loc="left", fontsize=8.5, fontweight="bold", color=TINTA)
    b.set_title("b. Terra e comida", loc="left", fontsize=8.5, fontweight="bold", color=TINTA)

    os.makedirs("paper", exist_ok=True)
    fig.savefig("paper/rebanho_aquecimento.pdf")
    fig.savefig("paper/rebanho_aquecimento.png", dpi=300)
    print(f"aquecimento atual: {DT_HOJE:.3f} C | rebanho do +1 C: {m_mais1:.2f} | com o dobro por animal: {m_dobro:.2f}")
    print(f"rebanho a pasto ocupa toda a terra sem gelo em {m_terra:.2f} vezes o atual")
    print(f"no rebanho do +1 C: terra {v_area:.0f}%, comida a pasto {v_past:.1f}%, confinado {v_conf:.1f}%;"
          f" hoje a pasto {npp_hoje:.1f}%; humanidade {100 * HANPP / NPP:.1f}%")


if __name__ == "__main__":
    main()
