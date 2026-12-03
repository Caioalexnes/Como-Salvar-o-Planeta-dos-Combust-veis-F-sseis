"""Baixa os dados de PIB e emissoes de CO2 da API do Banco Mundial.

Indicadores (World Development Indicators):
- NY.GDP.MKTP.CD: GDP (current US$)
- EN.GHG.CO2.MT.CE.AR5: Carbon dioxide (CO2) emissions (total) excluding LULUCF (Mt CO2e)

Entidades: Mundo (WLD), China (CHN), Brasil (BRA), Suecia (SWE), Islandia (ISL) e Japao (JPN).

Uso, a partir da raiz do repositorio:
    python code/02_baixar_dados_worldbank.py
ou especificando o arquivo de saida:
    python code/02_baixar_dados_worldbank.py data/worldbank_pib_co2_2026-12-01.csv
"""
import csv
import json
import os
import sys
import time
import urllib.request

SAIDA_PADRAO = "data/worldbank_pib_co2_2026-12-01.csv"

ENTIDADES = [
    ("WLD", "Mundo"),
    ("CHN", "China"),
    ("BRA", "Brasil"),
    ("SWE", "Suécia"),
    ("ISL", "Islândia"),
    ("JPN", "Japão"),
]


def baixar_indicador(codigos, indicador, tentativas=3):
    codigo_str = ";".join(codigos)
    url = (
        f"https://api.worldbank.org/v2/country/{codigo_str}/indicator/{indicador}"
        "?format=json&per_page=2000"
    )
    for tentativa in range(1, tentativas + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
                resultado = {c: {} for c in codigos}
                for linha in payload[1]:
                    iso3 = linha.get("countryiso3code")
                    if iso3 in resultado and linha["value"] is not None:
                        resultado[iso3][int(linha["date"])] = float(linha["value"])
                return resultado
        except Exception as erro:
            print(f"Tentativa {tentativa} falhou para {indicador}: {erro}", file=sys.stderr)
            time.sleep(2)
    raise RuntimeError(f"Nao foi possivel baixar o indicador {indicador}")


def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else SAIDA_PADRAO
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)

    codigos = [c for c, _ in ENTIDADES]
    pib_dados = baixar_indicador(codigos, "NY.GDP.MKTP.CD")
    co2_dados = baixar_indicador(codigos, "EN.GHG.CO2.MT.CE.AR5")

    total_linhas = 0
    with open(destino, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["country_code", "country_name", "year", "gdp_current_usd", "co2_mt_co2e"])
        for codigo, nome in ENTIDADES:
            anos = sorted(set(pib_dados[codigo].keys()) & set(co2_dados[codigo].keys()))
            for ano in anos:
                writer.writerow([
                    codigo,
                    nome,
                    ano,
                    f"{pib_dados[codigo][ano]:.2f}",
                    f"{co2_dados[codigo][ano]:.4f}",
                ])
                total_linhas += 1

    print(f"{destino}: {total_linhas} linhas gravadas ({len(ENTIDADES)} entidades).")


if __name__ == "__main__":
    main()
