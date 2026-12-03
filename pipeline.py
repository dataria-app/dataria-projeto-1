"""Baixa IPCA e Selic do Banco Central, carrega no DuckDB, limpa e faz o gráfico.

Uso (na pasta do projeto):
    python pipeline.py
"""

from pathlib import Path

import duckdb
import matplotlib
import requests

matplotlib.use("Agg")  # salva o PNG sem abrir janela
import matplotlib.pyplot as plt

PASTA = Path(__file__).resolve().parent
PASTA_BRUTO = PASTA / "dados" / "bruto"
BANCO = PASTA / "dados" / "inflacao_juros.duckdb"
PASTA_NO_SQL = PASTA.as_posix().replace("'", "''")  # no SQL, apóstrofo vai dobrado
PASTA_SQL = PASTA / "sql"

# ---- Missão 2: baixe as séries ----

DATA_INICIAL = "___"  # primeiro dia da janela, em dd/mm/aaaa
DATA_FINAL = "___"  # último dia da janela, em dd/mm/aaaa

SERIES = {
    "ipca": ___,  # código da série do IPCA
    "selic": ___,  # código da série da Selic acumulada no mês
}

URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"


def baixar() -> None:
    PASTA_BRUTO.mkdir(parents=True, exist_ok=True)
    for nome, codigo in SERIES.items():
        resposta = requests.get(
            URL.format(codigo=codigo),
            params={
                "formato": "___",
                "dataInicial": DATA_INICIAL,
                "dataFinal": DATA_FINAL,
            },
            timeout=60,
        )
        resposta.raise_for_status()
        destino = PASTA_BRUTO / f"{nome}.csv"
        destino.write_bytes(resposta.content)
        print(f"{nome}: salvo em {destino}")


# ---- Missões 3 e 4: rode os arquivos .sql (pronto) ----


def rodar_sql(con, arquivo: str) -> None:
    sql = (PASTA_SQL / arquivo).read_text(encoding="utf-8")
    con.execute(sql)
    print(f"ok: {arquivo}")


# ---- Missão 8: desenhe o gráfico ----


def grafico(con) -> None:
    sql = (PASTA_SQL / "03_grafico.sql").read_text(encoding="utf-8")
    linhas = con.execute(sql).fetchall()
    meses = [linha[0] for linha in linhas]
    ipca = [float(linha[___]) for linha in linhas]
    selic = [float(linha[___]) for linha in linhas]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(meses, selic, label="Selic (% ao mês)", linewidth=2)
    ax.plot(meses, ipca, label="IPCA (% no mês)", linewidth=1.5)
    ax.axhline(0, color="#999999", linewidth=0.8)
    ax.set_title("___")
    ax.set_ylabel("% ao mês")
    ax.legend()
    fig.tight_layout()
    fig.savefig(PASTA / "grafico.png", dpi=150)
    print(f"gráfico: {len(linhas)} meses")


def main() -> None:
    baixar()

    # Missão 3: apague o "# " do começo das três linhas abaixo e complete a lacuna.
    # with duckdb.connect(str(BANCO)) as con:
    #     con.execute(f"SET file_search_path = '{PASTA_NO_SQL}'")
    #     rodar_sql(con, "___")
        # Missão 4: troque esta linha por rodar_sql(con, "02_limpar.sql"), na mesma coluna do rodar_sql acima.
        # Missão 8: troque esta linha por grafico(con), na mesma coluna do rodar_sql acima.


if __name__ == "__main__":
    main()
