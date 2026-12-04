# Como Salvar o Planeta dos Combustíveis Fósseis?

Ensaio de Caio A. F. Cunha sobre o papel do dióxido de carbono na biosfera e na economia da energia, com o texto em LaTeX, os dados e os scripts que geram as figuras e os números processados.

**Situação:** em revisão final. A versão final será depositada no Zenodo, com DOI.

## Ensaio (`paper/`)

| Arquivo | Conteúdo |
|---|---|
| `como_salvar_o_planeta.tex` | Texto do ensaio |
| `como_salvar_o_planeta.pdf` | Versão compilada |
| `estoque_ppm_temperatura.pdf` e `.png` | Figura 1, gerada por `code/08_figura_estoque_ppm_temperatura.py` |
| `consumo_energia_exajoules_v2.png` | Figura 2, gerada por `code/01_figura_consumo_energia.py` |
| `indices_pib_energia_co2.pdf` e `.png` | Figura 3, gerada por `code/07_figura_indices_pib_energia_co2.py` |
| `rebanho_aquecimento.pdf` e `.png` | Figura 4, gerada por `code/10_figura_rebanho_aquecimento.py` |
| `suecia_islandia_anatomia_energia_co2.pdf` e `.png` | Figura complementar, fora do texto, gerada por `code/05_figura_suecia_islandia_anatomia.py` |

Para compilar, dentro de `paper/`:

```
latexmk -pdf como_salvar_o_planeta.tex
```

Pacotes LaTeX usados: `inputenc`, `fontenc`, `babel` (português do Brasil), `lmodern`, `geometry`, `amsmath`, `amssymb`, `graphicx`, `float`, `indentfirst`, `setspace`, `xcolor`, `natbib`, `xurl` e `hyperref`.

## Scripts (`code/`)

| Script | O que faz |
|---|---|
| `01_figura_consumo_energia.py` | Gera a Figura 2: consumo global de energia primária por fonte (EJ/ano) e por pessoa (GJ/pessoa), de 1965 ao último ano disponível. |
| `02_baixar_dados_worldbank.py` | Baixa da API do Banco Mundial o PIB em dólares correntes e as emissões de CO2 sem uso da terra de seis entidades: Mundo, China, Brasil, Suécia, Islândia e Japão. O ensaio usa só as emissões. |
| `04_baixar_owid_co2_suecia_islandia.py` | Baixa do Our World in Data as emissões territoriais e as baseadas no consumo da Suécia e da Islândia, de 1970 em diante. |
| `05_figura_suecia_islandia_anatomia.py` | Gera a figura complementar: a troca do petróleo por nuclear e hidreletricidade na Suécia, as emissões territoriais e de consumo suecas, a matriz elétrica, o petróleo e a origem das emissões na Islândia. |
| `06_baixar_pib_constante_worldbank.py` | Baixa da API do Banco Mundial o PIB a preços constantes (dólares de 2015) das mesmas seis entidades. |
| `07_figura_indices_pib_energia_co2.py` | Gera a Figura 3: PIB real, energia primária e emissões de CO2 em índice (1970 = 100), um painel por entidade, sem eixo duplo. |
| `08_figura_estoque_ppm_temperatura.py` | Gera a Figura 1: até onde o carbono fóssil pode levar a concentração de CO2 e a temperatura. Não lê dados; usa os parâmetros citados no ensaio. |
| `09_calculos_corais_nordhaus_iea.py` | Refaz as contas do parágrafo da Figura 1: o ano em que o CO2 chegaria ao limite dos corais e ao ótimo de Nordhaus, no ritmo atual e com a emissão caindo como no cenário de políticas anunciadas da IEA, e a soma das emissões de 2025 a 2050 nos dois cenários da IEA. |
| `10_figura_rebanho_aquecimento.py` | Gera a Figura 4: quantos bois seriam precisos para a pecuária, sozinha, aquecer o planeta mais 1 °C, e quanta terra e comida esse rebanho exigiria. Não lê dados; usa os números citados no ensaio. |

Requer Python 3 com `matplotlib`, `numpy` e `pandas`; o script 09 usa `openpyxl` para ler o arquivo da IEA. Os scripts de download usam só a biblioteca padrão.

Para refazer as figuras a partir das cópias datadas, da raiz do repositório:

```
python code/01_figura_consumo_energia.py
python code/05_figura_suecia_islandia_anatomia.py
python code/07_figura_indices_pib_energia_co2.py
python code/08_figura_estoque_ppm_temperatura.py
python code/10_figura_rebanho_aquecimento.py
```

Para refazer as contas citadas no texto:

```
python code/09_calculos_corais_nordhaus_iea.py
```

Os scripts de download (`02`, `04` e `06`) mostram como as cópias foram obtidas. Rodá-los de novo grava sobre a cópia datada com os dados do dia, que podem ter sido revistos pelos publicadores, e a conferência das somas SHA-256 deixa de bater.

## Dados (`data/`)

| Arquivo | Publicador | Origem | Acesso | Licença |
|---|---|---|---|---|
| `owid-energy-data_2026-11-30.csv` | Our World in Data, a partir do *Statistical Review of World Energy* (Energy Institute) e da U.S. Energy Information Administration | <https://github.com/owid/energy-data> | 30 nov. 2026 | Dados próprios do OWID: CC BY 4.0. Dados de terceiros seguem a licença dos publicadores originais. |
| `owid-co2-suecia-islandia_2026-12-01.csv` | Our World in Data, a partir do *Global Carbon Budget* | <https://github.com/owid/co2-data> | 1º dez. 2026 | Dados próprios do OWID: CC BY 4.0. Dados de terceiros seguem a licença dos publicadores originais. |
| `worldbank_pib_co2_2026-12-01.csv` | Banco Mundial, *World Development Indicators* (NY.GDP.MKTP.CD e EN.GHG.CO2.MT.CE.AR5) | <https://api.worldbank.org/v2/> | 1º dez. 2026 | CC BY 4.0 |
| `worldbank_pib_constante_2026-12-03.csv` | Banco Mundial, *World Development Indicators* (NY.GDP.MKTP.KD) | <https://api.worldbank.org/v2/> | 3 dez. 2026 | CC BY 4.0 |

Os publicadores atualizam esses arquivos, por isso o repositório guarda as cópias usadas no ensaio. As somas SHA-256 estão em `DATA_SHA256SUMS.txt`. Para conferir:

```
sha256sum -c DATA_SHA256SUMS.txt
```

O script 09 lê também o *World Energy Outlook 2026 Free Dataset* da Agência Internacional de Energia (IEA), que não está no repositório porque a licença dele (CC BY-NC-SA 4.0) é não comercial. Para refazer as somas, baixe-o em <https://www.iea.org/data-and-statistics/data-product/world-energy-outlook-2026-free-dataset-2> (conta gratuita da IEA) e salve como `data/WEO2026_Free_Dataset.xlsx`. A versão usada no ensaio tem SHA-256 `c69dd69a1b01cdddbe5f08eca19d4ceee530f8c01a62cd3f88b04381178d4c9a`. Sem o arquivo, o script calcula as datas com queda de 1% ao ano.

As datas em que o CO2 chegaria ao limite dos corais e ao ótimo de Nordhaus, e as somas das emissões de 2025 a 2050, vêm do script 09. Os demais números do texto vêm das fontes citadas na bibliografia do ensaio e não foram processados por script.

## Como citar

Use os metadados de `CITATION.cff`. O DOI do Zenodo será acrescentado aqui quando a versão final for depositada.

## Licença

- Código (`code/`): MIT, ver `LICENSE`.
- Texto e figuras (`paper/`): CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/deed.pt-br>.
- Dados (`data/`): pertencem aos publicadores originais, nas licenças indicadas acima.
