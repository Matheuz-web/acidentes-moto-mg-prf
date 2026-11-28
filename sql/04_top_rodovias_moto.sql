-- 04 | Top 10 rodovias (BR) com mais ocorrências envolvendo moto
SELECT
    br,
    COUNT(*)                                                        AS ocorrencias,
    SUM(envolve_moto)                                               AS ocorrencias_com_moto,
    ROUND(100.0 * SUM(envolve_moto) / COUNT(*), 1)                  AS pct_com_moto,
    SUM(CASE WHEN envolve_moto = 1 THEN n_mortos ELSE 0 END)        AS mortos_em_ocorr_com_moto
FROM ocorrencias
GROUP BY br
HAVING SUM(envolve_moto) >= 100
ORDER BY ocorrencias_com_moto DESC
LIMIT 10;
