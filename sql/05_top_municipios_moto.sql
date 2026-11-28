-- 05 | Top 10 municípios por ocorrências com moto (e quanto isso pesa no total do município)
SELECT
    municipio,
    COUNT(*)                                                        AS ocorrencias,
    SUM(envolve_moto)                                               AS ocorrencias_com_moto,
    ROUND(100.0 * SUM(envolve_moto) / COUNT(*), 1)                  AS pct_com_moto,
    SUM(CASE WHEN envolve_moto = 1 THEN n_mortos ELSE 0 END)        AS mortos_em_ocorr_com_moto
FROM ocorrencias
GROUP BY municipio
ORDER BY ocorrencias_com_moto DESC
LIMIT 10;
