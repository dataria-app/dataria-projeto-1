-- Missão 4: transforma texto em data e número.

CREATE OR REPLACE TABLE ipca AS
SELECT
    CAST(strptime(data, '___') AS DATE) AS mes,
    CAST(REPLACE(valor, '___', '___') AS DECIMAL(5, 2)) AS variacao
FROM ipca_bruto
WHERE CAST(strptime(data, '___') AS DATE)
    BETWEEN DATE '___' AND DATE '___';

-- Faça o mesmo para a Selic: tabela selic, colunas mes e taxa.
