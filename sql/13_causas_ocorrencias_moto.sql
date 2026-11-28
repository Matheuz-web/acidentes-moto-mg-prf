-- 13 | Principais causas das ocorrências com moto (registradas pela PRF)
SELECT
    causa_acidente,
    COUNT(*)                                                        AS ocorrencias,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1)              AS pct_do_total_moto,
    SUM(n_mortos)                                                   AS mortos
FROM ocorrencias
WHERE envolve_moto = 1
GROUP BY causa_acidente
ORDER BY ocorrencias DESC
LIMIT 10;
