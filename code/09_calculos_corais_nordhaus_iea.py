"""Calculos do texto: quando o CO2 chegaria aos limites dos corais e ao otimo de Nordhaus.

Reproduz os numeros do paragrafo que acompanha a Figura 1:
- no ritmo atual (42 Gt de CO2 por ano, constante), com metade absorvida por oceanos e
  florestas, o ano em que a concentracao chega a 450 e 500 ppm, o limite dos corais
  (Hoegh-Guldberg et al., 2007), e ao otimo de Nordhaus em equilibrio, 2,6 C
  (Barrage e Nordhaus, 2024), com sensibilidade climatica de 2,16 C (Lewis, 2022)
  a 3 C (IPCC, 2021) por duplicacao;
- as mesmas datas com a emissao caindo no ritmo anual do cenario de politicas
  anunciadas da IEA de 2025 a 2050, mantido depois de 2050, e o teto de concentracao
  que essa queda permite;
- a soma das emissoes de 2025 a 2050 nos dois cenarios da IEA (so as leis em vigor e
  politicas anunciadas), pela regra do trapezio entre os anos publicados.

Parametros do ensaio: 420 ppm em 2025, 280 ppm antes da industria, 7,8 Gt de CO2 por ppm.
Datas arredondadas para o ano mais proximo.

Dados da IEA: World Energy Outlook 2026 Free Dataset, aba "World CO2 Emissions",
linha "Total CO2" (energia, processos industriais e queima em tocha). O arquivo nao
esta no repositorio, porque a licenca e CC BY-NC-SA 4.0. Baixar em
https://www.iea.org/data-and-statistics/data-product/world-energy-outlook-2026-free-dataset-2
(conta gratuita da IEA) e salvar como data/WEO2026_Free_Dataset.xlsx.
Sem o arquivo, o script usa queda de 1% ao ano e nao calcula as somas.

Uso, a partir da raiz do repositorio:
    python code/09_calculos_corais_nordhaus_iea.py
"""
import math
import os

PPM_2025 = 420.0
PPM_PRE = 280.0
GT_POR_PPM = 7.8
ABSORVIDA = 0.5
RITMO = 42.0  # Gt de CO2 por ano, incluindo o uso da terra
ANO0 = 2025
ECS = (2.16, 3.0)
OTIMO_NORDHAUS = 2.6  # C acima do periodo pre-industrial
CORAIS = (450.0, 500.0)
LAVOURAS = 1000.0
ARQ_IEA = "data/WEO2026_Free_Dataset.xlsx"
QUEDA_SEM_IEA = 0.01
CPS = "Current Policies Scenario"
STEPS = "Stated Policies Scenario"


def gt_ate(ppm):
    """Gt de CO2 emitidas a partir de 2025 para a concentracao chegar a ppm."""
    return (ppm - PPM_2025) * GT_POR_PPM / (1 - ABSORVIDA)


def ano_ritmo_atual(ppm):
    return ANO0 + gt_ate(ppm) / RITMO


def ano_em_queda(ppm, queda):
    """Emissao RITMO * (1 - queda)^t; devolve None se a concentracao nunca chega a ppm."""
    k = -math.log(1 - queda)
    total = RITMO / k
    g = gt_ate(ppm)
    if g >= total:
        return None
    return ANO0 - math.log(1 - g * k / RITMO) / k


def teto_em_queda(queda):
    k = -math.log(1 - queda)
    return PPM_2025 + (RITMO / k) * (1 - ABSORVIDA) / GT_POR_PPM


def ppm_para(temperatura, ecs):
    return PPM_PRE * 2 ** (temperatura / ecs)


def ano(x):
    return "nunca" if x is None else str(int(math.floor(x + 0.5)))


def ler_iea(caminho):
    import openpyxl

    ws = openpyxl.load_workbook(caminho, read_only=True, data_only=True)["World CO2 Emissions"]
    linhas = list(ws.iter_rows(values_only=True))
    cab_cen, cab_ano = linhas[0], linhas[6]
    total = next(l for l in linhas if isinstance(l[9], str) and l[9].startswith("Total CO"))
    cen = {}
    atual = None
    for j, (c, a) in enumerate(zip(cab_cen, cab_ano)):
        if c is not None:
            atual = c
        if isinstance(a, int) and isinstance(total[j], (int, float)) and atual in (CPS, STEPS):
            cen.setdefault(atual, {})[a] = total[j] / 1000  # Mt -> Gt
    return cen


def soma_trapezio(serie):
    anos = sorted(serie)
    return sum((b - a) * (serie[a] + serie[b]) / 2 for a, b in zip(anos, anos[1:]))


def main():
    queda = QUEDA_SEM_IEA
    if os.path.exists(ARQ_IEA):
        cen = ler_iea(ARQ_IEA)
        print("Cenarios da IEA, Total CO2 (Gt por ano):")
        for nome in (CPS, STEPS):
            s = cen[nome]
            taxa = (s[2050] / s[2025]) ** (1 / 25) - 1
            pontos = ", ".join(f"{a}: {v:.1f}" for a, v in sorted(s.items()))
            print(f"  {nome}: {pontos}; variacao anual {taxa * 100:.2f}%;"
                  f" soma de 2025 a 2050: {soma_trapezio(s):.0f} Gt")
        s = cen[STEPS]
        queda = 1 - (s[2050] / s[2025]) ** (1 / 25)
    else:
        print(f"{ARQ_IEA} nao encontrado: queda de {QUEDA_SEM_IEA * 100:.0f}% ao ano, sem as somas.")

    print(f"\nDatas, com metade do CO2 absorvida, a partir de {PPM_2025:.0f} ppm em {ANO0}:")
    print(f"  {'Limite':<34}{'ppm':>6}{'ritmo atual':>13}{'em queda':>10}")
    alvos = [("corais, inicio", CORAIS[0]), ("corais, fim", CORAIS[1])]
    alvos += [(f"otimo de Nordhaus, ECS {e:.2f} C", ppm_para(OTIMO_NORDHAUS, e)) for e in sorted(ECS, reverse=True)]
    alvos.append(("lavouras", LAVOURAS))
    for nome, ppm in alvos:
        print(f"  {nome:<34}{ppm:>6.0f}{ano(ano_ritmo_atual(ppm)):>13}{ano(ano_em_queda(ppm, queda)):>10}")
    print(f"\nQueda de {queda * 100:.2f}% ao ano: a concentracao para em {teto_em_queda(queda):.0f} ppm.")


if __name__ == "__main__":
    main()
