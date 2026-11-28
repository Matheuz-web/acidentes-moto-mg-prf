-- 09 | Governador Valadares x resto de MG (rodovias federais, 2023-2025)
SELECT
    CASE WHEN municipio = 'GOVERNADOR VALADARES' THEN 'Governador Valadares'
         ELSE 'Resto de MG' END                                     AS local,
    COUNT(*)                                                        AS ocorrencias,
    SUM(envolve_moto)                                               AS ocorrencias_com_moto,
    ROUND(100.0 * SUM(envolve_moto) / COUNT(*), 1)                  AS pct_com_moto,
    SUM(n_mortos)                                                   AS mortos,
    ROUND(100.0 * SUM(CASE WHEN classificacao_acidente = 'Com Vítimas Fatais' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_ocorrencias_fatais
FROM ocorrencias
GROUP BY local
ORDER BY ocorrencias DESC;
