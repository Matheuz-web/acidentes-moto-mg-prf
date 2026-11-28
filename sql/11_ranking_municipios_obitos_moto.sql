-- 11 | Ranking de municípios por óbitos de ocupantes de moto (CTE + função de janela RANK)
WITH obitos_moto AS (
    SELECT
        o.municipio,
        COUNT(*)        AS ocupantes_moto,
        SUM(e.mortos)   AS obitos
    FROM envolvidos e
    JOIN ocorrencias o ON o.id = e.id
    WHERE e.eh_moto = 1 AND e.tem_pessoa = 1
    GROUP BY o.municipio
)
SELECT
    RANK() OVER (ORDER BY obitos DESC)                              AS posicao,
    municipio,
    ocupantes_moto,
    obitos,
    ROUND(100.0 * obitos / ocupantes_moto, 1)                       AS pct_obitos
FROM obitos_moto
ORDER BY posicao, municipio
LIMIT 10;
