# Inflação e juros do Banco Central

![Estrutura](../../actions/workflows/conferir.yml/badge.svg)

Modelo do Projeto 1 da [Dataria](https://github.com/dataria-app). Você completa um pipeline em Python e DuckDB que baixa o IPCA e a Selic do Banco Central, limpa e responde: os juros ganham da inflação?

O passo a passo fica no app. Aqui está a pasta pronta, com lacunas marcadas com `___`.

## Comece

**Com o Git.** Em **Use this template**, escolha **Create a new repository** e clone o seu repositório.

**Sem o Git.** Em **Code**, escolha **Download ZIP**, extraia e entre na pasta que tem o `requirements.txt`. O Git só faz falta no fim, para publicar.

Na pasta, com o Python 3.11 ou mais novo, crie e ative a venv.

Windows (PowerShell):

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS e Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Com `(.venv)` no começo da linha, instale as bibliotecas:

```bash
python -m pip install -r requirements.txt
```

## Confira

```bash
python dataria.py conferir 1
```

O conferidor olha se os arquivos, as tabelas e as colunas existem e mostra um código com os valores que as suas consultas devolveram. Cole o código na missão, no app. O conferidor não sabe as respostas, não acessa a internet e não envia nada; ele roda as suas consultas.

## A pasta

| Arquivo       | O que é                                                  |
| ------------- | -------------------------------------------------------- |
| `pipeline.py` | baixa, carrega, limpa e desenha o gráfico                |
| `sql/`        | a carga, a limpeza, as perguntas e a consulta do gráfico |
| `consulta.py` | roda uma consulta no banco                               |
| `dataria.py`  | o conferidor; `dataria.json` diz o que ele olha          |
| `dados/`      | criada quando você roda; não vai para o GitHub           |

O selo no topo confere só a estrutura: os arquivos no lugar e nenhum dado no Git. Ele não confere respostas.

No fim, troque este README pelo do kit do projeto.

## Dados e licença

Os dados não estão aqui: o `pipeline.py` baixa do Banco Central do Brasil (SGS, séries 433 e 4390). A série 433 é dado original do IBGE.

Contém informação da série 4390 do Banco Central do Brasil, disponibilizada sob a [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).

O código do modelo é MIT (`LICENSE`). Na parte que você escrever, o copyright é seu: acrescente uma linha com o seu nome no `LICENSE`, se quiser, e mantenha a que já está lá.

Projeto independente, sem vínculo com o Banco Central, o IBGE ou o GitHub.
