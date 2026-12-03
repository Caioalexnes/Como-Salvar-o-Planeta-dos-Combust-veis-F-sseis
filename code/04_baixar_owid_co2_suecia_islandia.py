"""Baixa o recorte de emissoes territoriais vs. consumo (OWID / Global Carbon Budget).

Salva apenas os dados de Suecia e Islandia (1970 em diante) a partir do
repositorio oficial do Our World in Data (owid/co2-data) para manter o
repositorio enxuto e totalmente reproduzivel.

Uso, a partir da raiz do repositorio:
    python code/04_baixar_owid_co2_suecia_islandia.py
"""
import csv
import io
import os
import sys
import urllib.request

URL_OWID_CO2 = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
SAIDA_PADRAO = "data/owid-co2-suecia-islandia_2026-12-01.csv"

PAISES = {"Sweden", "Iceland"}
COLUNAS = [
    "country",
    "iso_code",
    "year",
    "co2",
    "consumption_co2",
    "trade_co2",
    "trade_co2_share",
    "oil_co2",
    "coal_co2",
    "gas_co2",
    "cement_co2",
    "other_industry_co2",
]


def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else SAIDA_PADRAO
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)

    req = urllib.request.Request(URL_OWID_CO2, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        texto = resp.read().decode("utf-8")

    total = 0
    with open(destino, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUNAS)
        writer.writeheader()
        for linha in csv.DictReader(io.StringIO(texto)):
            if linha["country"] in PAISES and int(linha["year"]) >= 1970:
                writer.writerow({k: linha.get(k, "") for k in COLUNAS})
                total += 1

    print(f"{destino}: {total} linhas gravadas (Sweden e Iceland, 1970+).")


if __name__ == "__main__":
    main()
