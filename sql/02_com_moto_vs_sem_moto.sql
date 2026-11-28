-- 02 | Ocorrências com moto x sem moto: quantas, quantos mortos e % de ocorrências fatais
SELECT
    CASE envolve_moto WHEN 1 THEN 'Com moto' ELSE 'Sem moto' END    AS grupo,
    COUNT(*)                                                        AS ocorrencias,
    SUM(n_mortos)                                                   AS mortos,
    ROUND(100.0 * SUM(CASE WHEN classificacao_acidente = 'Com Vítimas Fatais' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_ocorrencias_fatais,
    ROUND(100.0 * SUM(n_mortos) / COUNT(*), 1)                      AS mortos_por_100_ocorrencias
FROM ocorrencias
GROUP BY envolve_moto
ORDER BY envolve_moto DESC;
