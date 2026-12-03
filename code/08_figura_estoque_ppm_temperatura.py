"""Figura: ate onde o carbono fossil pode levar o CO2 e a temperatura.

Nao baixa dados: usa apenas os parametros citados no ensaio.
- 7,8 Gt de CO2 por ppm na atmosfera; concentracao atual de 420 ppm
- estoque de carbono fossil no subsolo: cerca de 10.000 GtC (Winkelmann et al., 2015)
- sensibilidade climatica: 2,16 C (Lewis, 2022) a 3 C (IPCC, 2021) por duplicacao
- referencias no painel b: 1,37 C observado (Forster et al., 2026); 2,6 C em 2100 na
  trajetoria otima do DICE-2023 (Barrage e Nordhaus, 2024)
- limites: corais 450-500 ppm (Hoegh-Guldberg et al., 2007); lavouras 1.000 ppm
  (Reuveni e Bugbee, 1997); 5.000 e 40.000 ppm para o ser humano (NIOSH, 1994)

Dois paineis com o mesmo eixo horizontal, sem eixo duplo. Area hachurada = impossivel.

Uso, a partir da raiz do repositorio:
    python code/08_figura_estoque_ppm_temperatura.py
Gera paper/estoque_ppm_temperatura.pdf e .png.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PPM_HOJE = 420.0
PPM_PRE = 280.0
GT_POR_PPM = 7.8
ESTOQUE_GTC = 10_000
CO2_POR_C = 44.0 / 12.0
ESTOQUE = ESTOQUE_GTC * CO2_POR_C / 1000  # mil Gt de CO2
RITMO = 42.0  # Gt de CO2 por ano
ECS = (2.16, 3.0)
XMAX = 42.0

AZUL, LARANJA, VERDE = "#257de0", "#f47230", "#00b894"
TINTA, TINTA2, GRADE = "#191919", "#666666", "#e6e6e6"
CINZA_IMP = "#9a9a9a"


def ppm(x_mil, absorvida):
    return PPM_HOJE + (1 - absorvida) * x_mil * 1000 / GT_POR_PPM


def temp(c, s):
    return s * np.log2(c / PPM_PRE)


def br(v, casas=1):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def estilo(ax):
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bdbdbd")
    ax.tick_params(colors=TINTA2, length=2.5, width=0.6)


def hachura_estoque(ax, y0, y1):
    ax.fill_between([ESTOQUE, XMAX], y0, y1, facecolor="#f3f3f3", edgecolor=CINZA_IMP,
                    hatch="////", lw=0, zorder=0)
    ax.axvline(ESTOQUE, color="#7a7a7a", lw=0.9, zorder=2)


def main():
    plt.rcParams.update({"font.size": 7.5, "font.family": "DejaVu Sans", "hatch.linewidth": 0.4})
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.2), sharex=True, constrained_layout=True,
                               gridspec_kw={"height_ratios": [1.35, 1]})
    x = np.linspace(0, ESTOQUE, 400)
    casos = [(0.0, "Sem absorção", LARANJA), (0.5, "Metade absorvida", AZUL)]

    # ---- painel A: concentracao
    Y0, Y1 = 300, 80_000
    a.set_yscale("log")
    a.set_ylim(Y0, Y1)
    a.set_xlim(0, XMAX)
    hachura_estoque(a, Y0, Y1)
    a.fill_between(x, ppm(x, 0.0), Y1, facecolor="#f3f3f3", edgecolor=CINZA_IMP,
                   hatch="....", lw=0, zorder=0)
    a.axhspan(450, 500, color=VERDE, alpha=0.22, lw=0, zorder=1)
    limites = [(40_000, "40.000 ppm: perigo imediato à vida"),
               (5_000, "5.000 ppm: limite numa jornada de trabalho"),
               (1_000, "1.000 ppm: ótimo das lavouras")]
    for y, rot in limites:
        a.axhline(y, color="#444444", lw=0.8, ls=(0, (4, 2)), zorder=2)
        if y == 1_000:  # abaixo da linha e a direita, longe das curvas
            a.text(ESTOQUE - 0.4, y / 1.06, rot, color=TINTA, fontsize=7, va="top", ha="right", zorder=5)
        else:
            a.text(0.4, y * 1.07, rot, color=TINTA, fontsize=7, va="bottom", ha="left", zorder=5)
    a.text(ESTOQUE - 0.4, 505, "450 a 500 ppm: ponto de virada dos corais", color="#00715a",
           fontsize=7, va="bottom", ha="right", zorder=5)
    for abs_, rot, cor in casos:
        y = ppm(x, abs_)
        a.plot(x, y, color=cor, lw=2, zorder=4, solid_capstyle="round")
        a.plot([ESTOQUE], [y[-1]], "o", ms=3.5, color=cor, zorder=5)
        txt = f"{rot}: chega a {br(y[-1], 0)} ppm"
        if abs_ == 0.0:  # rotulo na area livre acima da curva, com fio ate ela
            a.annotate(txt, xy=(11.0, ppm(11.0, abs_)), xytext=(2.0, 3_000), ha="left", va="center",
                       fontsize=7, color=TINTA, zorder=6,
                       bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"),
                       arrowprops=dict(arrowstyle="-", color="#9e9e9e", lw=0.6, shrinkA=0, shrinkB=1))
        else:
            a.text(22.0, ppm(22.0, abs_) / 1.22, txt, ha="left", va="top", fontsize=7, color=TINTA, zorder=6)
    a.text(18, 14_000, "Acima do pior caso:\ninalcançável queimando carbono fóssil",
           ha="center", va="center", fontsize=7, color=TINTA2, zorder=5,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
    a.text((ESTOQUE + XMAX) / 2, 2_000, "Impossível:\nnão existe\ncarbono fóssil\npara queimar",
           ha="center", va="center", fontsize=7, color=TINTA, zorder=5,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
    a.set_ylabel("CO$_2$ na atmosfera (ppm, escala log.)", color=TINTA2)
    a.set_yticks([300, 500, 1000, 2000, 5000, 10000, 20000, 40000])
    a.set_yticklabels([br(v, 0) for v in [300, 500, 1000, 2000, 5000, 10000, 20000, 40000]])
    a.minorticks_off()
    a.grid(axis="y", color=GRADE, lw=0.6, zorder=0)
    estilo(a)

    # ---- painel B: temperatura de equilibrio
    T1 = 14
    b.set_ylim(0, T1)
    hachura_estoque(b, 0, T1)
    finais = {}
    for abs_, rot, cor in casos:
        c = ppm(x, abs_)
        lo, hi = temp(c, ECS[0]), temp(c, ECS[1])
        b.fill_between(x, lo, hi, color=cor, alpha=0.25, lw=0, zorder=3)
        b.plot(x, lo, color=cor, lw=1.2, zorder=4)
        b.plot(x, hi, color=cor, lw=1.2, zorder=4)
        finais[rot] = (lo[-1], hi[-1])
        xr = 20.0
        if abs_ == 0.0:
            b.text(ESTOQUE - 0.4, hi[-1] + 0.35, f"{rot}: chega a {br(lo[-1])} a {br(hi[-1])} °C",
                   ha="right", va="bottom", fontsize=7, color=TINTA, zorder=6)
        else:
            b.text(xr, temp(ppm(xr, abs_), ECS[0]) - 0.35, f"{rot}: chega a {br(lo[-1])} a {br(hi[-1])} °C",
                   ha="left", va="top", fontsize=7, color=TINTA, zorder=6)
    referencias = [(2.6, "2,6 °C: trajetória ótima do modelo de Nordhaus (DICE) em 2100"),
                   (1.37, "1,37 °C: aquecimento já observado")]
    for y, rot in referencias:
        b.axhline(y, color="#444444", lw=0.8, ls=(0, (4, 2)), zorder=5)
        b.text(13.0, y + 0.12, rot, ha="left", va="bottom", fontsize=7, color=TINTA, zorder=6)
    b.set_ylabel("Aquecimento de equilíbrio (°C)", color=TINTA2)
    b.set_xlabel("CO$_2$ emitido a partir de hoje (mil Gt)", color=TINTA2)
    b.grid(axis="y", color=GRADE, lw=0.6, zorder=0)
    estilo(b)

    # ---- referencia comum: um seculo no ritmo atual
    sec = RITMO * 100 / 1000
    for ax in (a, b):
        ax.axvline(sec, color="#7a7a7a", lw=0.8, ls=(0, (1, 2)), zorder=2)
    b.text(sec + 0.4, T1 * 0.97, f"um século no ritmo\natual ({br(RITMO, 0)} Gt/ano)",
           ha="left", va="top", fontsize=7, color=TINTA2)
    b.text((ESTOQUE + XMAX) / 2, T1 * 0.45,
           f"todo o carbono fóssil estimado:\n{br(ESTOQUE_GTC, 0)} GtC = {br(ESTOQUE, 1)} mil Gt de CO$_2$",
           ha="center", va="center", rotation=90, fontsize=7, color=TINTA, zorder=6,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
    a.set_title("a. Concentração", loc="left", fontsize=8.5, fontweight="bold", color=TINTA)
    b.set_title("b. Temperatura de equilíbrio, sensibilidade de 2,16 a 3 °C por duplicação",
                loc="left", fontsize=8.5, fontweight="bold", color=TINTA)

    os.makedirs("paper", exist_ok=True)
    fig.savefig("paper/estoque_ppm_temperatura.pdf")
    fig.savefig("paper/estoque_ppm_temperatura.png", dpi=300)
    x5 = (5000 - PPM_HOJE) * GT_POR_PPM
    x40 = (40000 - PPM_HOJE) * GT_POR_PPM
    print("estoque (Gt CO2):", round(ESTOQUE * 1000), "| 5.000 ppm exige:", round(x5),
          "| 40.000 ppm exige:", round(x40), f"({x40 / (ESTOQUE * 1000):.1f} vezes o estoque)")
    print("ppm final:", {r: round(ppm(ESTOQUE, a_)) for a_, r, _ in casos})
    print("temperatura final:", {k: (round(v[0], 1), round(v[1], 1)) for k, v in finais.items()})
    print("1.000 ppm:", round(temp(1000, ECS[0]), 1), "a", round(temp(1000, ECS[1]), 1), "C")


if __name__ == "__main__":
    main()
