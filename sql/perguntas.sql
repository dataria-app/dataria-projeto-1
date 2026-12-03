-- Missões 5 a 7: as perguntas do projeto. Deixe as linhas -- P1. a -- P6. como estão:
-- o conferidor acha cada consulta por elas.

-- P1. Em quantos meses houve deflação (IPCA negativo)?
SELECT ___
FROM ipca
WHERE ___;

-- P2. Qual ano teve a maior média mensal de IPCA?
SELECT ___ AS ano, ROUND(AVG(variacao), 2) AS media
FROM ipca
GROUP BY ___
ORDER BY ___
LIMIT 1;

-- P3. Qual foi a média mensal da Selic em 2020?
SELECT ROUND(AVG(taxa), 2) AS media
FROM selic
WHERE ___;

-- P4. Quantos meses em cada faixa de Selic?
-- alta: 0,9 ou mais; media: de 0,5 até abaixo de 0,9; baixa: o resto.
SELECT
    CASE
        WHEN ___ THEN 'alta'
        WHEN ___ THEN 'media'
        ELSE 'baixa'
    END AS faixa,
    COUNT(*) AS meses
FROM selic
GROUP BY faixa;

-- P5. Em quantos meses o IPCA passou a Selic do mesmo mês?
SELECT COUNT(*) AS meses
FROM ipca AS i
JOIN selic AS s ON ___
WHERE ___;

-- P6. Em que ano isso aconteceu mais vezes?
-- Parta da P5: agrupe por ano e ordene pela contagem.
-- O ano na primeira coluna; o ano com mais meses na primeira linha.
