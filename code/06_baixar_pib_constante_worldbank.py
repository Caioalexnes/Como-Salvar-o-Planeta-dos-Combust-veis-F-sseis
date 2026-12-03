"""Baixa o PIB a precos constantes (US$ de 2015) da API do Banco Mundial.

Indicador (World Development Indicators):
- NY.GDP.MKTP.KD: GDP (constant 2015 US$)

O PIB em dolares correntes (NY.GDP.MKTP.CD, usado no script 02) mistura
crescimento real com inflacao e cambio. Para comparar producao com energia
e emissoes, o PIB precisa estar a precos constantes.

Entidades: Mundo (WLD), China (CHN), Brasil (BRA), Suecia (SWE), Islandia (ISL) e Japao (JPN).

Uso, a partir da raiz do repositorio:
    python code/06_baixar_pib_constante_worldbank.py
"""
import csv
import json
import os
import sys
import time
import urllib.request

SAIDA_PADRAO = "data/worldbank_pib_constante_2026-12-03.csv"
INDICADOR = "NY.GDP.MKTP.KD"
ENTIDADES = [
    ("WLD", "Mundo"),
    ("CHN", "China"),
    ("BRA", "Brasil"),
    ("SWE", "Suécia"),
    ("ISL", "Islândia"),
    ("JPN", "Japão"),
]


def baixar(codigos, indicador, tentativas=3):
    url = (
        f"https://api.worldbank.org/v2/country/{';'.join(codigos)}/indicator/{indicador}"
        "?format=json&per_page=4000"
    )
    for tentativa in range(1, tentativas + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            dados = {c: {} for c in codigos}
            for linha in payload[1]:
                iso3 = linha.get("countryiso3code")
                if iso3 in dados and linha["value"] is not None:
                    dados[iso3][int(linha["date"])] = float(linha["value"])
            return dados
        except Exception as erro:
            print(f"Tentativa {tentativa} falhou: {erro}", file=sys.stderr)
            time.sleep(2)
    raise RuntimeError(f"Nao foi possivel baixar {indicador}")


def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else SAIDA_PADRAO
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    dados = baixar([c for c, _ in ENTIDADES], INDICADOR)
    n = 0
    with open(destino, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["country_code", "country_name", "year", "gdp_constant_2015_usd"])
        for codigo, nome in ENTIDADES:
            for ano in sorted(dados[codigo]):
                w.writerow([codigo, nome, ano, f"{dados[codigo][ano]:.2f}"])
                n += 1
    print(f"{destino}: {n} linhas gravadas.")


if __name__ == "__main__":
    main()
