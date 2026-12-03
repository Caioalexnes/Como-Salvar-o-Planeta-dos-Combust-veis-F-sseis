"""Figuras de PIB vs. Emissoes de CO2 (Banco Mundial, 1970-2024).

Gera os graficos individuais (serie temporal em eixo duplo + dispersao direta)
para China, Mundo, Brasil, Suecia, Islandia e Japao, alem do painel comparativo
internacional, lendo exclusivamente o CSV local datado em data/.

Uso, a partir da raiz do repositorio:
    python code/03_figuras_pib_co2_worldbank.py
ou, com outros caminhos:
    python code/03_figuras_pib_co2_worldbank.py <entrada.csv> <pasta_saida>
"""
import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ENTRADA = "data/worldbank_pib_co2_2026-12-01.csv"
PASTA_SAIDA = "paper"

# (codigo, nome, slug, divisor_pib, unidade_pib, curto_pib, divisor_co2, unidade_co2, curto_co2)
ENTIDADES = [
    ("CHN", "China", "china", 1e12, "Trilhões de US$", "tri", 1e3, "Gt $\\mathrm{CO_2e}$", "Gt"),
    ("WLD", "Mundo", "mundo", 1e12, "Trilhões de US$", "tri", 1e3, "Gt $\\mathrm{CO_2e}$", "Gt"),
    ("BRA", "Brasil", "brasil", 1e12, "Trilhões de US$", "tri", 1.0, "Mt $\\mathrm{CO_2e}$", "Mt"),
    ("SWE", "Suécia", "suecia", 1e9, "Bilhões de US$", "bi", 1.0, "Mt $\\mathrm{CO_2e}$", "Mt"),
    ("ISL", "Islândia", "islandia", 1e9, "Bilhões de US$", "bi", 1.0, "Mt $\\mathrm{CO_2e}$", "Mt"),
    ("JPN", "Japão", "japao", 1e12, "Trilhões de US$", "tri", 1e3, "Gt $\\mathrm{CO_2e}$", "Gt"),
]

CUSTOM_LABELS = {
    "CHN": {
        1970: (1.6, 0.55),
        2001: (3.6, 2.95),
        2008: (2.2, 8.85),
        2013: (7.0, 12.15),
        2024: (16.2, 14.30),
    },
    "WLD": {
        1970: (15.0, 14.2),
        1990: (14.5, 29.0),
        2005: (37.0, 36.2),
        2024: (102.0, 32.5),
    },
    "BRA": {
        1970: (0.28, 95.0),
        1990: (0.14, 305.0),
        2005: (0.68, 430.0),
        2014: (2.28, 600.0),
        2024: (2.28, 375.0),
    },
    "SWE": {
        1970: (105.0, 102.0),
        1990: (250.0, 74.0),
        2005: (425.0, 66.0),
        2024: (575.0, 24.0),
    },
    "ISL": {
        1970: (4.2, 1.78),
        1990: (10.5, 2.25),
        2005: (19.5, 2.65),
        2009: (10.5, 4.12),
        2024: (29.5, 3.80),
    },
    "JPN": {
        1970: (0.85, 0.78),
        1990: (2.05, 1.28),
        2005: (3.45, 1.42),
        2013: (5.65, 1.45),
        2024: (3.10, 0.84),
    },
}


def br(val, dec=2):
    return f"{val:.{dec}f}".replace(".", ",")


def carregar_dados(caminho_csv):
    dados = {}
    with open(caminho_csv, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cod = r["country_code"]
            dados.setdefault(cod, {})[int(r["year"])] = (
                float(r["gdp_current_usd"]),
                float(r["co2_mt_co2e"]),
            )
    return dados


def gerar_grafico_individual(info, serie_dict, pasta_saida):
    code, name, slug, gdp_div, gdp_unit, gdp_short, co2_div, co2_unit, co2_short = info
    yrs = sorted(serie_dict.keys())
    gdp = np.array([serie_dict[y][0] / gdp_div for y in yrs])
    co2 = np.array([serie_dict[y][1] / co2_div for y in yrs])

    r_lin = float(np.corrcoef(gdp, co2)[0, 1])
    r2_lin = r_lin ** 2
    r_log = float(np.corrcoef(np.log(gdp), np.log(co2))[0, 1])
    r2_log = r_log ** 2

    fig, (ax1, ax3) = plt.subplots(
        1, 2, figsize=(14.0, 5.7), dpi=300, gridspec_kw={"width_ratios": [1.15, 1]}
    )
    fig.patch.set_facecolor("white")

    color_gdp = "#1B4F72"
    color_co2 = "#C0392B"

    # Painel A: Evolucao temporal
    ax1.set_facecolor("#FAFAFA")
    ax1.grid(True, linestyle="--", alpha=0.35, color="#888888")

    l1 = ax1.plot(yrs, gdp, color=color_gdp, linewidth=2.4, label=f"PIB ({gdp_unit} correntes)")
    ax1.fill_between(yrs, gdp, color=color_gdp, alpha=0.08)
    ax1.set_xlabel("Ano", fontsize=10.8, fontweight="bold", color="#222222")
    ax1.set_ylabel(f"PIB ({gdp_unit})", fontsize=10.8, fontweight="bold", color=color_gdp)
    ax1.tick_params(axis="y", labelcolor=color_gdp, labelsize=9.8)
    ax1.tick_params(axis="x", labelsize=9.8)
    ax1.set_xlim(yrs[0], yrs[-1] + 1.5)
    ax1.set_ylim(0, max(gdp) * 1.20)
    ax1.spines["top"].set_visible(False)

    ax2 = ax1.twinx()
    l2 = ax2.plot(yrs, co2, color=color_co2, linewidth=2.4, label=f"Emissões de $\\mathrm{{CO_2}}$ ({co2_unit})")
    ax2.set_ylabel(f"Emissões de $\\mathrm{{CO_2}}$ ({co2_unit})", fontsize=10.8, fontweight="bold", color=color_co2)
    ax2.tick_params(axis="y", labelcolor=color_co2, labelsize=9.8)
    ax2.set_ylim(0, max(co2) * 1.20)
    ax2.spines["top"].set_visible(False)

    if code == "CHN":
        ax1.axvline(2001, color="#555555", linestyle=":", linewidth=1.3, alpha=0.85)
        ax1.text(2000.2, max(gdp) * 0.86, "Entrada na OMC\n(2001)", fontsize=8.8, color="#444444", va="top", ha="right")

    ax1.scatter([yrs[-1]], [gdp[-1]], color=color_gdp, s=42, zorder=6)
    ax2.scatter([yrs[-1]], [co2[-1]], color=color_co2, s=42, zorder=5)

    leg_loc = "lower left" if code == "SWE" else "upper left"
    lines = l1 + l2
    ax1.legend(lines, [l.get_label() for l in lines], loc=leg_loc, frameon=True,
               facecolor="white", edgecolor="#CCCCCC", fontsize=9.0)

    dec_g = 1 if gdp[-1] >= 10 else 2
    dec_c = 1 if co2[-1] >= 10 else 2
    end_box = (
        f"Em {yrs[-1]}:\n"
        f"PIB: US$ {br(gdp[-1], dec_g)} {gdp_short}\n"
        f"$\\mathrm{{CO_2}}$: {br(co2[-1], dec_c)} {co2_short}"
    )
    box_loc = (0.03, 0.96) if code == "SWE" else (0.03, 0.78)
    ax1.text(box_loc[0], box_loc[1], end_box, transform=ax1.transAxes, fontsize=8.8,
             va="top", ha="left",
             bbox=dict(boxstyle="round,pad=0.38", facecolor="white", edgecolor="#BBBBBB", alpha=0.94))
    ax1.set_title(f"A. Evolução Histórica: PIB e $\\mathrm{{CO_2}}$ ({yrs[0]}–{yrs[-1]})",
                  fontsize=11.3, fontweight="bold", pad=11, color="#111111")

    # Painel B: Dispersao direta
    ax3.set_facecolor("#FAFAFA")
    ax3.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)

    ax3.plot(gdp, co2, color="#888888", linewidth=1.2, alpha=0.55, zorder=2)
    sc = ax3.scatter(gdp, co2, c=yrs, cmap="viridis", s=42, edgecolors="white", linewidth=0.5, zorder=4)
    cbar = plt.colorbar(sc, ax=ax3, pad=0.02)
    cbar.set_label("Ano", fontsize=9.5, fontweight="bold", color="#333333")
    cbar.ax.tick_params(labelsize=8.8)

    if code == "CHN":
        b_pow, log_a_pow = np.polyfit(np.log(gdp), np.log(co2), 1)
        x_fit = np.linspace(max(0.05, min(gdp)), max(gdp) * 1.03, 200)
        y_fit = np.exp(log_a_pow) * (x_fit ** b_pow)
        lbl_fit = f"Ajuste potência ($\\mathrm{{CO_2}} \\propto \\mathrm{{PIB}}^{{{br(b_pow, 2)}}}$)"
    else:
        slope, intercept = np.polyfit(gdp, co2, 1)
        x_fit = np.linspace(min(gdp), max(gdp), 150)
        y_fit = slope * x_fit + intercept
        lbl_fit = "Tendência linear"

    ax3.plot(x_fit, y_fit, color="#C0392B", linestyle="--", linewidth=1.5, alpha=0.82, zorder=3, label=lbl_fit)

    for ky, (tx, ty) in CUSTOM_LABELS[code].items():
        if ky in serie_dict:
            gx = serie_dict[ky][0] / gdp_div
            cy = serie_dict[ky][1] / co2_div
            ax3.annotate(str(ky), xy=(gx, cy), xytext=(tx, ty),
                         fontsize=8.8, fontweight="bold", color="#222222",
                         bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.75),
                         arrowprops=dict(arrowstyle="-", color="#555555", lw=0.9))

    stats_text = (
        f"Correlação ({yrs[0]}–{yrs[-1]}, n = {len(yrs)})\n"
        f"Linear:  $r = {br(r_lin, 3)}$  ($R^2 = {br(r2_lin, 3)}$)\n"
        f"Log-Log: $r = {br(r_log, 3)}$  ($R^2 = {br(r2_log, 3)}$)"
    )
    if code == "SWE":
        st_pos, leg3_loc = (0.96, 0.94, "top", "right"), "lower left"
    else:
        st_pos, leg3_loc = (0.96, 0.06, "bottom", "right"), "upper left"

    ax3.text(st_pos[0], st_pos[1], stats_text, transform=ax3.transAxes, fontsize=8.9,
             va=st_pos[2], ha=st_pos[3],
             bbox=dict(boxstyle="round,pad=0.42", facecolor="white", edgecolor="#BBBBBB", alpha=0.95))
    ax3.legend(loc=leg3_loc, frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=8.8)

    ax3.set_xlabel(f"PIB ({gdp_unit} correntes)", fontsize=10.8, fontweight="bold", color="#222222")
    ax3.set_ylabel(f"Emissões de $\\mathrm{{CO_2}}$ ({co2_unit})", fontsize=10.8, fontweight="bold", color="#222222")
    ax3.set_xlim(-0.04 * max(gdp), max(gdp) * 1.10)
    ax3.set_ylim(0, max(co2) * 1.18)
    ax3.set_title("B. Cruzamento Direto: PIB vs. $\\mathrm{CO_2}$", fontsize=11.3, fontweight="bold", pad=11, color="#111111")

    fig.suptitle(f"{name}: Crescimento Econômico (PIB) e Emissões de $\\mathrm{{CO_2}}$ ({yrs[0]}–{yrs[-1]})",
                 fontsize=13.8, fontweight="bold", y=0.985, color="#111111")
    fig.text(0.5, 0.012,
             f"Fonte: Banco Mundial — World Development Indicators (NY.GDP.MKTP.CD e EN.GHG.CO2.MT.CE.AR5, excluindo LULUCF). Série comum: {yrs[0]}–{yrs[-1]}.",
             ha="center", fontsize=8.6, color="#555555", style="italic")

    plt.tight_layout(rect=[0, 0.035, 1, 0.94])

    png_path = os.path.join(pasta_saida, f"{slug}_pib_co2.png")
    pdf_path = os.path.join(pasta_saida, f"{slug}_pib_co2.pdf")
    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)
    plt.close(fig)

    return {
        "yrs": yrs, "gdp": gdp, "co2": co2,
        "r_lin": r_lin, "r2_lin": r2_lin, "r_log": r_log, "r2_log": r2_log,
    }


def gerar_painel_comparativo(entidades_comp, resumo, pasta_saida):
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.2), dpi=300)
    fig.patch.set_facecolor("white")
    axes_flat = axes.flatten()

    color_gdp = "#1B4F72"
    color_co2 = "#C0392B"

    for idx, info in enumerate(entidades_comp):
        code, name, slug, gdp_div, gdp_unit, gdp_short, co2_div, co2_unit, co2_short = info
        ax = axes_flat[idx]
        st = resumo[code]
        yrs, gdp, co2 = st["yrs"], st["gdp"], st["co2"]

        ax.set_facecolor("#FAFAFA")
        ax.grid(True, linestyle="--", alpha=0.35, color="#888888")
        ax.spines["top"].set_visible(False)

        ax.plot(yrs, gdp, color=color_gdp, linewidth=2.2)
        ax.fill_between(yrs, gdp, color=color_gdp, alpha=0.07)
        ax.set_ylabel(f"PIB ({gdp_unit})", fontsize=9.2, fontweight="bold", color=color_gdp)
        ax.tick_params(axis="y", labelcolor=color_gdp, labelsize=8.6)
        ax.tick_params(axis="x", labelsize=8.6)
        ax.set_xlim(yrs[0], yrs[-1] + 1)
        ax.set_ylim(0, max(gdp) * 1.18)

        ax2 = ax.twinx()
        ax2.plot(yrs, co2, color=color_co2, linewidth=2.2)
        ax2.set_ylabel(f"$\\mathrm{{CO_2}}$ ({co2_unit})", fontsize=9.2, fontweight="bold", color=color_co2)
        ax2.tick_params(axis="y", labelcolor=color_co2, labelsize=8.6)
        ax2.set_ylim(0, max(co2) * 1.18)
        ax2.spines["top"].set_visible(False)

        ax.set_title(f"{name}  (r = {br(st['r_lin'], 2)} | log-log r = {br(st['r_log'], 2)})",
                     fontsize=10.8, fontweight="bold", pad=8, color="#111111")

        dec_g = 1 if gdp[-1] >= 10 else 2
        dec_c = 1 if co2[-1] >= 10 else 2
        badge = f"2024: US$ {br(gdp[-1], dec_g)} {gdp_short} | {br(co2[-1], dec_c)} {co2_short}"
        pos_y = 0.06 if code == "SWE" else 0.93
        va_b = "bottom" if code == "SWE" else "top"
        ax.text(0.03, pos_y, badge, transform=ax.transAxes, fontsize=8.1, va=va_b, ha="left",
                bbox=dict(boxstyle="round,pad=0.28", facecolor="white", edgecolor="#CCCCCC", alpha=0.92))

    handles = [
        Line2D([0], [0], color=color_gdp, lw=2.5, label="PIB (US$ correntes — eixo esquerdo)"),
        Line2D([0], [0], color=color_co2, lw=2.5, label="Emissões de $\\mathrm{CO_2}$ (excluindo LULUCF — eixo direito)"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.942), ncol=2,
               frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=10.0)

    fig.suptitle("Comparativo Internacional: PIB vs. Emissões de $\\mathrm{CO_2}$ (1970–2024)",
                 fontsize=15.0, fontweight="bold", y=0.985, color="#111111")
    fig.text(0.5, 0.01,
             "Fonte: Banco Mundial — World Development Indicators (NY.GDP.MKTP.CD e EN.GHG.CO2.MT.CE.AR5, excluindo LULUCF). Série comum: 1970–2024.",
             ha="center", fontsize=9.0, color="#555555", style="italic")

    plt.tight_layout(rect=[0, 0.03, 1, 0.905])
    fig.savefig(os.path.join(pasta_saida, "comparativo_pib_co2_paises.png"), dpi=300)
    fig.savefig(os.path.join(pasta_saida, "comparativo_pib_co2_paises.pdf"))
    plt.close(fig)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else ENTRADA
    out_dir = sys.argv[2] if len(sys.argv) > 2 else PASTA_SAIDA
    os.makedirs(out_dir, exist_ok=True)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#444444",
        "axes.linewidth": 0.9,
    })

    dados = carregar_dados(src)
    resumo = {}
    for info in ENTIDADES:
        code = info[0]
        resumo[code] = gerar_grafico_individual(info, dados[code], out_dir)
        st = resumo[code]
        print(f"{info[1]} ({code}): r={st['r_lin']:.3f}, r_log={st['r_log']:.3f} -> {out_dir}/{info[2]}_pib_co2.[png|pdf]")

    # Painel 2x3 completo com todas as 6 entidades (Mundo, China, Brasil, Suecia, Islandia, Japao)
    ordem_painel = [ENTIDADES[1], ENTIDADES[0], ENTIDADES[2], ENTIDADES[3], ENTIDADES[4], ENTIDADES[5]]
    gerar_painel_comparativo(ordem_painel, resumo, out_dir)
    print(f"Painel comparativo (6 entidades) salvo em {out_dir}/comparativo_pib_co2_paises.[png|pdf]")


if __name__ == "__main__":
    main()
