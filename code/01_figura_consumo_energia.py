"""Figura 1 do ensaio "Como Salvar o Planeta dos Combustíveis Fósseis?".

Gera o gráfico de consumo global de energia primária por fonte (EJ/ano) e o
consumo por pessoa (GJ/pessoa), 1965 até o último ano disponível, a partir da
cópia datada do conjunto de dados de energia do Our World in Data.

Uso, a partir da raiz do repositório:
    python code/01_figura_consumo_energia.py
ou, com outros caminhos:
    python code/01_figura_consumo_energia.py <entrada.csv> <saida.png>

Conversões: 1 TWh = 0,0036 EJ; 1 kWh = 0,0036 GJ.
"Outras renováveis" = renováveis totais menos hidrelétrica (eólica, solar,
biocombustíveis e demais renováveis). Energia primária pelo método da
substituição, como no conjunto de dados de origem.
"""
import csv
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ENTRADA = "data/owid-energy-data_2026-11-30.csv"
SAIDA = "paper/consumo_energia_exajoules_v2.png"

src = sys.argv[1] if len(sys.argv) > 1 else ENTRADA
out = sys.argv[2] if len(sys.argv) > 2 else SAIDA

rows = [r for r in csv.DictReader(open(src, encoding="utf-8"))
        if r["country"] == "World" and r.get("primary_energy_consumption")]
yrs = [int(r["year"]) for r in rows]
TWH2EJ = 0.0036


def g(r, k):
    return float(r[k]) if r.get(k) else 0.0


series = [
    ("Carvão", [g(r, "coal_consumption") * TWH2EJ for r in rows]),
    ("Petróleo", [g(r, "oil_consumption") * TWH2EJ for r in rows]),
    ("Gás natural", [g(r, "gas_consumption") * TWH2EJ for r in rows]),
    ("Nuclear", [g(r, "nuclear_consumption") * TWH2EJ for r in rows]),
    ("Hidrelétrica", [g(r, "hydro_consumption") * TWH2EJ for r in rows]),
    ("Outras renováveis", [(g(r, "renewables_consumption") - g(r, "hydro_consumption")) * TWH2EJ for r in rows]),
]
pc = [g(r, "energy_per_capita") * 0.0036 for r in rows]  # kWh/pessoa -> GJ/pessoa
colors = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.2), sharex=True,
                           gridspec_kw={"height_ratios": [2.3, 1], "hspace": 0.28})
fig.subplots_adjust(left=0.09, right=0.74, top=0.93, bottom=0.07)

# Painel superior: consumo por fonte, empilhado
a.stackplot(yrs, [s[1] for s in series], colors=colors, edgecolor="white", linewidth=0.9)
a.set_title("Consumo global de energia primária por fonte", loc="left", color=INK, fontsize=10, fontweight="bold")
a.set_ylabel("Exajoules por ano")
a.grid(axis="y", color=GRID, linewidth=0.6)
a.set_axisbelow(True)
for s in ("top", "right"):
    a.spines[s].set_visible(False)
a.set_xlim(yrs[0], yrs[-1])
a.set_ylim(0, 700)

# Rótulos diretos à direita (fazem as vezes de legenda), com separação mínima
cum, mids = 0.0, []
for name, vals in series:
    mids.append(cum + vals[-1] / 2)
    cum += vals[-1]
min_gap = 30.0
pos = list(mids)
for i in range(1, len(pos)):
    if pos[i] - pos[i - 1] < min_gap:
        pos[i] = pos[i - 1] + min_gap
for (name, vals), m, p, c in zip(series, mids, pos, colors):
    a.annotate(f"{name}  {vals[-1]:.0f}", xy=(yrs[-1], m), xytext=(yrs[-1] + 2.2, p),
               textcoords="data", va="center", ha="left", color=INK, fontsize=8, annotation_clip=False,
               arrowprops=dict(arrowstyle="-", color=c, lw=1.6, shrinkA=0, shrinkB=0))
a.annotate(f"Total {cum:.0f} EJ", xy=(yrs[-1], cum), xytext=(yrs[-1] + 2.2, cum + 25), color=INK,
           fontsize=8, fontweight="bold", va="center", annotation_clip=False)

# Painel inferior: consumo por pessoa
b.plot(yrs, pc, color="#257de0", lw=2)
b.set_title("Consumo por pessoa", loc="left", color=INK, fontsize=10, fontweight="bold")
b.set_ylabel("Gigajoules por pessoa")
b.grid(axis="y", color=GRID, linewidth=0.6)
b.set_axisbelow(True)
for s in ("top", "right"):
    b.spines[s].set_visible(False)
b.set_ylim(0, 90)
for yr in (yrs[0], 2009, 2020, yrs[-1]):
    i = yrs.index(yr)
    v = pc[i]
    b.plot([yr], [v], "o", ms=4.5, color="#257de0", mec="white", mew=1.2)
    off = -14 if yr in (2009, 2020) else 8
    ha = "left" if yr == yrs[0] else "center"
    b.annotate(f"{v:.0f}", xy=(yr, v), xytext=(0, off), textcoords="offset points",
               ha=ha, color=INK, fontsize=8)
b.set_xticks(list(range(1965, yrs[-1] + 1, 10)) + [yrs[-1]])

fig.savefig(out, dpi=300)
print(f"{out}: {yrs[0]}-{yrs[-1]}, total {cum:.0f} EJ, por pessoa {pc[0]:.0f} -> {pc[-1]:.0f} GJ")
