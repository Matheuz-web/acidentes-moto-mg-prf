-- 01 | Visão geral: ocorrências, mortes e participação de motos por ano (MG, rodovias federais)
SELECT
    ano,
    COUNT(*)                                                        AS ocorrencias,
    SUM(CASE WHEN classificacao_acidente = 'Com Vítimas Fatais' THEN 1 ELSE 0 END) AS ocorrencias_fatais,
    SUM(n_mortos)                                                   AS mortos,
    SUM(envolve_moto)                                               AS ocorrencias_com_moto,
    ROUND(100.0 * SUM(envolve_moto) / COUNT(*), 1)                  AS pct_ocorrencias_com_moto
FROM ocorrencias
GROUP BY ano
ORDER BY ano;
