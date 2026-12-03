"""Figura complementar: Anatomia energetica e contabil de Suecia e Islandia (1970-2024).

Combina os dados locais do Our World in Data (energia primaria e Global Carbon Budget)
em 4 paineis:
  A. Suecia: substituicao de petroleo por nuclear + hidreletrica (1970-2024)
  B. Suecia: CO2 territorial vs. CO2 baseado no consumo (vazamento via importacao de bens)
  C. Islandia: matriz eletrica 100% renovavel (hidro + geotermica) vs. consumo crescente de petroleo
  D. Islandia: decomposicao do CO2 territorial por fonte (petroleo, carvao, cimento e outros)

Uso, a partir da raiz do repositorio:
    python code/05_figura_suecia_islandia_anatomia.py
"""
import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CSV_ENERGIA = "data/owid-energy-data_2026-11-30.csv"
CSV_CO2 = "data/owid-co2-suecia-islandia_2026-12-01.csv"
SAIDA_BASE = "paper/suecia_islandia_anatomia_energia_co2"


def flt(val):
    return float(val) if val not in ("", None) else np.nan


def carregar_energia(caminho):
    out = {"Sweden": [], "Iceland": []}
    with open(caminho, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c = r["country"]
            y = int(r["year"])
            if c in out and 1970 <= y <= 2024:
                out[c].append({
                    "year": y,
                    "oil": flt(r.get("oil_consumption")),
                    "nuclear": flt(r.get("nuclear_consumption")),
                    "hydro": flt(r.get("hydro_consumption")),
                    "other_ren": flt(r.get("other_renewable_consumption")),
                    "net_imp": flt(r.get("net_elec_imports")),
                })
    for c in out:
        out[c].sort(key=lambda d: d["year"])
    return out


def carregar_co2(caminho):
    out = {"Sweden": [], "Iceland": []}
    with open(caminho, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c = r["country"]
            y = int(r["year"])
            if c in out and 1970 <= y <= 2024:
                out[c].append({
                    "year": y,
                    "co2": flt(r.get("co2")),
                    "cons_co2": flt(r.get("consumption_co2")),
                    "trade_share": flt(r.get("trade_co2_share")),
                    "oil_co2": flt(r.get("oil_co2")),
                    "coal_co2": flt(r.get("coal_co2")),
                    "cement_co2": flt(r.get("cement_co2")),
                    "other_ind_co2": flt(r.get("other_industry_co2")),
                })
    for c in out:
        out[c].sort(key=lambda d: d["year"])
    return out


def br(val, dec=1):
    return f"{val:.{dec}f}".replace(".", ",")


def main():
    energia_path = sys.argv[1] if len(sys.argv) > 1 else CSV_ENERGIA
    co2_path = sys.argv[2] if len(sys.argv) > 2 else CSV_CO2
    saida_base = sys.argv[3] if len(sys.argv) > 3 else SAIDA_BASE
    os.makedirs(os.path.dirname(saida_base) or ".", exist_ok=True)

    en = carregar_energia(energia_path)
    co2 = carregar_co2(co2_path)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#444444",
        "axes.linewidth": 0.9,
    })

    fig, axes = plt.subplots(2, 2, figsize=(15.0, 9.6), dpi=300)
    fig.patch.set_facecolor("white")
    axA, axB, axC, axD = axes.flatten()

    # ==========================================================
    # PAINEL A: Suecia — Petroleo vs Nuclear + Hidreletrica
    # ==========================================================
    swe_e = [d for d in en["Sweden"] if not np.isnan(d["oil"])]
    yr_a = np.array([d["year"] for d in swe_e])
    oil_a = np.array([d["oil"] for d in swe_e])
    nuc_a = np.array([0.0 if np.isnan(d["nuclear"]) else d["nuclear"] for d in swe_e])
    hyd_a = np.array([0.0 if np.isnan(d["hydro"]) else d["hydro"] for d in swe_e])

    axA.set_facecolor("#FAFAFA")
    axA.grid(True, linestyle="--", alpha=0.35, color="#888888")
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)

    axA.axvspan(1972, 1985, color="#F39C12", alpha=0.10, label="Expansão nuclear (12 reatores, 1972–85)")
    axA.plot(yr_a, oil_a, color="#C0392B", lw=2.5, label="Petróleo (TWh primários)")
    axA.plot(yr_a, nuc_a, color="#D68910", lw=2.4, label="Nuclear (TWh primários)")
    axA.plot(yr_a, hyd_a, color="#1B4F72", lw=2.2, label="Hidrelétrica (TWh primários)")

    axA.axvline(1973, color="#555555", ls=":", lw=1.2)
    axA.text(1973.6, 462, "Choque do Petróleo (1973)", fontsize=8.2, color="#444444", va="top")

    axA.axvline(1991, color="#2E7D32", ls="--", lw=1.3)
    axA.text(1991.8, 462, "Imposto de\nCarbono (1991)", fontsize=8.2, color="#2E7D32", va="top", fontweight="bold")

    axA.annotate("370 TWh\n(1980)", xy=(1980, 369.6), xytext=(1982.5, 365),
                 fontsize=8.3, fontweight="bold", color="#C0392B",
                 arrowprops=dict(arrowstyle="->", color="#C0392B", lw=0.9))
    axA.annotate("190 TWh (1990)", xy=(1990, 189.6), xytext=(1985.5, 88),
                 fontsize=8.3, fontweight="bold", color="#C0392B",
                 bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#C0392B", lw=0.7, alpha=0.92),
                 arrowprops=dict(arrowstyle="->", color="#C0392B", lw=0.9))

    axA.text(0.98, 0.05, "Em 2024: exportou 33,4 TWh líquidos de eletricidade\n(fósseis = apenas 1,2% da geração elétrica)",
             transform=axA.transAxes, fontsize=8.2, ha="right", va="bottom",
             bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#BBBBBB", alpha=0.94))

    axA.set_title("A. Suécia: Substituição de Petróleo por Nuclear + Hidrelétrica", fontsize=11.2, fontweight="bold", pad=10, color="#111111")
    axA.set_ylabel("Energia Primária (TWh / ano)", fontsize=10.0, fontweight="bold", color="#222222")
    axA.set_xlim(1970, 2025)
    axA.set_ylim(0, 480)
    axA.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=8.2)

    # ==========================================================
    # PAINEL B: Suecia — CO2 Territorial vs Consumo
    # ==========================================================
    swe_c = co2["Sweden"]
    yr_b = np.array([d["year"] for d in swe_c])
    terr_b = np.array([d["co2"] for d in swe_c])
    cons_b = np.array([d["cons_co2"] for d in swe_c])

    mask_cons = ~np.isnan(cons_b)
    yr_bc = yr_b[mask_cons]
    terr_bc = terr_b[mask_cons]
    cons_bc = cons_b[mask_cons]

    axB.set_facecolor("#FAFAFA")
    axB.grid(True, linestyle="--", alpha=0.35, color="#888888")
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)

    axB.plot(yr_b, terr_b, color="#1B4F72", lw=2.5, label="$\\mathrm{CO_2}$ Territorial (inventário nacional)")
    axB.plot(yr_bc, cons_bc, color="#C0392B", lw=2.5, label="$\\mathrm{CO_2}$ por Consumo (ajustado ao comércio)")
    axB.fill_between(yr_bc, terr_bc, cons_bc, color="#E74C3C", alpha=0.18,
                     label="$\\mathrm{CO_2}$ líquido importado em bens")

    axB.axvline(1991, color="#2E7D32", ls="--", lw=1.2, alpha=0.8)
    axB.text(1991.8, 121, "Imposto de\nCarbono (1991)", fontsize=8.1, color="#2E7D32", va="top")

    # End-point annotations
    axB.scatter([yr_bc[-1]], [cons_bc[-1]], color="#C0392B", s=40, zorder=5)
    axB.scatter([yr_b[-1]], [terr_b[-1]], color="#1B4F72", s=40, zorder=5)

    last_gap_pct = (cons_bc[-1] / terr_bc[-1] - 1.0) * 100.0
    axB.annotate(f"Consumo: {br(cons_bc[-1])} Mt ({yr_bc[-1]})",
                 xy=(yr_bc[-1], cons_bc[-1]), xytext=(2004.5, 97),
                 fontsize=8.5, fontweight="bold", color="#C0392B",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#C0392B", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.0))

    axB.annotate(f"Territorial: {br(terr_b[-1])} Mt ({yr_b[-1]})",
                 xy=(yr_b[-1], terr_b[-1]), xytext=(2004.5, 19),
                 fontsize=8.5, fontweight="bold", color="#1B4F72",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#1B4F72", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#1B4F72", lw=1.0))

    axB.text(2013.5, 57.0, f"+{br(last_gap_pct, 0)}% acima do\nterritorial em {yr_bc[-1]}",
             fontsize=8.3, fontweight="bold", color="#922B21", ha="center", va="center")

    axB.set_title("B. Suécia: Emissões Territoriais vs. Pegada de Consumo", fontsize=11.2, fontweight="bold", pad=10, color="#111111")
    axB.set_ylabel("Emissões de $\\mathrm{CO_2}$ (Mt / ano)", fontsize=10.0, fontweight="bold", color="#222222")
    axB.set_xlim(1970, 2025.5)
    axB.set_ylim(0, 128)
    axB.legend(loc="lower left", frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=8.3)

    # ==========================================================
    # PAINEL C: Islandia — Hidro + Geotermica vs Petroleo
    # ==========================================================
    isl_e = [d for d in en["Iceland"] if not np.isnan(d["oil"])]
    yr_c = np.array([d["year"] for d in isl_e])
    oil_c = np.array([d["oil"] for d in isl_e])
    hyd_c = np.array([0.0 if np.isnan(d["hydro"]) else d["hydro"] for d in isl_e])
    geo_c = np.array([0.0 if np.isnan(d["other_ren"]) else d["other_ren"] for d in isl_e])

    axC.set_facecolor("#FAFAFA")
    axC.grid(True, linestyle="--", alpha=0.35, color="#888888")
    axC.spines["top"].set_visible(False)
    axC.spines["right"].set_visible(False)

    axC.plot(yr_c, hyd_c, color="#1B4F72", lw=2.4, label="Hidrelétrica (TWh primários)")
    axC.plot(yr_c, geo_c, color="#1E8449", lw=2.4, label="Geotérmica / Outras Renováveis")
    axC.plot(yr_c, oil_c, color="#C0392B", lw=2.5, label="Petróleo (quase dobrou: 5,9 → 11,3 TWh)")

    axC.axvline(1973, color="#555555", ls=":", lw=1.2)
    axC.text(1973.6, 39.5, "Choque de 1973:\nrede geotérmica", fontsize=8.1, color="#444444", va="top")

    axC.axvline(2007, color="#1B4F72", ls="--", lw=1.2, alpha=0.8)
    axC.text(2006.3, 39.5, "Usina Kárahnjúkar\n+ Alumínio (2007)", fontsize=8.1, color="#1B4F72", va="top", ha="right")

    axC.scatter([yr_c[-1]], [oil_c[-1]], color="#C0392B", s=40, zorder=5)
    axC.annotate(f"{br(oil_c[-1])} TWh ({yr_c[-1]})\n(quase 2× 1970)",
                 xy=(yr_c[-1], oil_c[-1]), xytext=(2009.5, 2.2),
                 fontsize=8.3, fontweight="bold", color="#C0392B",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#C0392B", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#C0392B", lw=0.9))

    axC.set_title("C. Islândia: Rede Elétrica 100% Renovável, mas Petróleo em Alta", fontsize=11.2, fontweight="bold", pad=10, color="#111111")
    axC.set_xlabel("Ano", fontsize=10.0, fontweight="bold", color="#222222")
    axC.set_ylabel("Energia Primária (TWh / ano)", fontsize=10.0, fontweight="bold", color="#222222")
    axC.set_xlim(1970, 2025.5)
    axC.set_ylim(0, 42)
    axC.legend(loc="upper left", bbox_to_anchor=(0.0, 0.80), frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=8.2)

    # ==========================================================
    # PAINEL D: Islandia — Decomposicao do CO2 Territorial
    # ==========================================================
    isl_c = co2["Iceland"]
    yr_d = np.array([d["year"] for d in isl_c])
    oil_d = np.array([0.0 if np.isnan(d["oil_co2"]) else d["oil_co2"] for d in isl_c])
    coal_d = np.array([0.0 if np.isnan(d["coal_co2"]) else d["coal_co2"] for d in isl_c])
    cem_d = np.array([
        (0.0 if np.isnan(d["cement_co2"]) else d["cement_co2"]) +
        (0.0 if np.isnan(d["other_ind_co2"]) else d["other_ind_co2"])
        for d in isl_c
    ])
    tot_d = np.array([d["co2"] for d in isl_c])

    axD.set_facecolor("#FAFAFA")
    axD.grid(True, linestyle="--", alpha=0.35, color="#888888")
    axD.spines["top"].set_visible(False)
    axD.spines["right"].set_visible(False)

    axD.stackplot(
        yr_d, oil_d, coal_d, cem_d,
        labels=[
            "Petróleo e derivados",
            "Carvão",
            "Cimento e outros processos",
        ],
        colors=["#C0392B", "#5D6D7E", "#BDC3C7"],
        alpha=0.82,
        edgecolor="white",
        linewidth=0.6,
    )
    axD.plot(yr_d, tot_d, color="#1A1A1A", lw=1.6, ls="-", label="$\\mathrm{CO_2}$ territorial total (GCB)")

    axD.axvline(2008, color="#6C3483", ls="--", lw=1.25)
    axD.text(2007.3, 4.45, "Crise de 2008 →\nBoom do turismo aéreo", fontsize=8.1, color="#6C3483", va="top", ha="right", fontweight="bold")

    axD.text(0.02, 0.96,
             "Exclusão contábil (UNFCCC/IPCC):\n"
             "Aviação internacional (Aeroporto de Keflavík)\n"
             "e navegação internacional ficam FORA da conta\n"
             "territorial nacional de $\\mathrm{CO_2}$.",
             transform=axD.transAxes, fontsize=8.1, va="top", ha="left",
             bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#6C3483", alpha=0.94, lw=0.85))

    pct_vs_1970 = (tot_d[-1] / tot_d[0] - 1.0) * 100.0
    axD.annotate(f"{br(tot_d[-1], 2)} Mt ({yr_d[-1]})\n(+{br(pct_vs_1970, 0)}% vs. 1970)",
                 xy=(yr_d[-1], tot_d[-1]), xytext=(2011.5, 4.02),
                 fontsize=8.3, fontweight="bold", color="#1A1A1A",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#444444", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#1A1A1A", lw=0.9))

    axD.set_title("D. Islândia: Composição do $\\mathrm{CO_2}$ Territorial (e o Que Fica Fora)", fontsize=11.2, fontweight="bold", pad=10, color="#111111")
    axD.set_xlabel("Ano", fontsize=10.0, fontweight="bold", color="#222222")
    axD.set_ylabel("Emissões de $\\mathrm{CO_2}$ (Mt / ano)", fontsize=10.0, fontweight="bold", color="#222222")
    axD.set_xlim(1970, 2025.5)
    axD.set_ylim(0, 4.75)
    axD.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CCCCCC", fontsize=7.9)

    fig.suptitle("Suécia e Islândia: Política Energética Firme vs. Limites da Contabilidade Territorial (1970–2024)",
                 fontsize=14.0, fontweight="bold", y=0.985, color="#111111")
    fig.text(0.5, 0.01,
             "Fontes: Our World in Data / Energy Institute (energia primária) e Global Carbon Budget / OWID (emissões territoriais, setoriais e baseadas no consumo).",
             ha="center", fontsize=8.8, color="#555555", style="italic")

    plt.tight_layout(rect=[0, 0.03, 1, 0.955])

    png_out = f"{saida_base}.png"
    pdf_out = f"{saida_base}.pdf"
    fig.savefig(png_out, dpi=300)
    fig.savefig(pdf_out)
    plt.close(fig)
    print(f"Salvo em {png_out} e {pdf_out}")


if __name__ == "__main__":
    main()
