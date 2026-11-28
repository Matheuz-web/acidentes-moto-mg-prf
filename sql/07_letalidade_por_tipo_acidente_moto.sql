-- 07 | Tipos de acidente com moto: volume e mortes por 100 ocorrências (mín. 100 ocorrências)
SELECT
    tipo_acidente,
    COUNT(*)                                                        AS ocorrencias,
    SUM(n_mortos)                                                   AS mortos,
    ROUND(100.0 * SUM(n_mortos) / COUNT(*), 1)                      AS mortos_por_100_ocorrencias
FROM ocorrencias
WHERE envolve_moto = 1
GROUP BY tipo_acidente
HAVING COUNT(*) >= 100
ORDER BY mortos_por_100_ocorrencias DESC;
