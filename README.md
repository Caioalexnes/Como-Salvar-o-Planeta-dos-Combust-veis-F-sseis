# Como Salvar o Planeta dos Combustíveis Fósseis?

Ensaio de Caio A. F. Cunha sobre o papel do dióxido de carbono na biosfera e na economia da energia, com o texto em LaTeX, os dados e o script da Figura 1.

**Situação:** em elaboração. Os trechos em vermelho no PDF marcam pontos que o autor ainda vai completar.

## Ensaio (`paper/`)

| Arquivo | Conteúdo |
|---|---|
| `como_salvar_o_planeta.tex` | Texto do ensaio |
| `como_salvar_o_planeta.pdf` | Versão compilada |
| `consumo_energia_exajoules_v2.png` | Figura 1, gerada por `code/01_figura_consumo_energia.py` |

Para compilar, dentro de `paper/`:

```
latexmk -pdf como_salvar_o_planeta.tex
```

Pacotes LaTeX usados: `babel` (português do Brasil), `natbib`, `xurl`, `xcolor`, `hyperref`, `graphicx`, `float`, `setspace`, `amsmath`, `lmodern`.

## Script (`code/`)

| Script | O que faz |
|---|---|
| `01_figura_consumo_energia.py` | Lê a cópia datada dos dados de energia do Our World in Data e gera a Figura 1: consumo global de energia primária por fonte (EJ/ano) e consumo por pessoa (GJ/pessoa), de 1965 ao último ano disponível. |

Requer Python 3 e `matplotlib`. Da raiz do repositório:

```
python code/01_figura_consumo_energia.py
```

## Dados (`data/`)

| Arquivo | Publicador | Origem | Acesso | Licença |
|---|---|---|---|---|
| `owid-energy-data_2026-11-30.csv` | Our World in Data, a partir do *Statistical Review of World Energy* (Energy Institute) e da U.S. Energy Information Administration | <https://github.com/owid/energy-data> | 30 nov. 2026 | Dados próprios do OWID: CC BY 4.0. Dados de terceiros seguem a licença dos publicadores originais. |

O Our World in Data atualiza o arquivo periodicamente, por isso o repositório guarda a cópia usada no ensaio. A soma SHA-256 está em `DATA_SHA256SUMS.txt`. Para conferir:

```
sha256sum -c DATA_SHA256SUMS.txt
```

Os demais números do texto (Energy Institute 2026, Ember 2025 e 2026, Ipea, ICCT e outros) vêm das fontes citadas na bibliografia do ensaio e não foram processados por script.

## Como citar

Use os metadados de `CITATION.cff`. O DOI do Zenodo será acrescentado aqui quando a versão final for depositada.

## Licença

- Código (`code/`): MIT, ver `LICENSE`.
- Texto e figura (`paper/`): CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/deed.pt-br>.
- Dados (`data/`): pertencem aos publicadores originais, nas licenças indicadas acima.
