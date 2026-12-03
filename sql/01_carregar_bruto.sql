-- Missão 3: carrega os CSVs do jeito que vieram, tudo como texto.

CREATE OR REPLACE TABLE ipca_bruto AS
SELECT *
FROM read_csv('dados/bruto/ipca.csv', delim = '___', header = true, all_varchar = true);

CREATE OR REPLACE TABLE selic_bruta AS
SELECT *
FROM read_csv('___', delim = '___', header = true, all_varchar = true);
