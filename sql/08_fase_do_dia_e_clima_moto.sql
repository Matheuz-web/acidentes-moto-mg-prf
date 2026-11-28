-- 08 | Letalidade das ocorrências com moto por fase do dia e por condição do tempo
SELECT 'fase_do_dia' AS dimensao, fase_dia AS categoria,
       COUNT(*) AS ocorrencias, SUM(n_mortos) AS mortos,
       ROUND(100.0 * SUM(n_mortos) / COUNT(*), 1) AS mortos_por_100_ocorrencias
FROM ocorrencias
WHERE envolve_moto = 1
GROUP BY fase_dia
UNION ALL
SELECT 'condicao_do_tempo', COALESCE(condicao_meteorologica, 'Não informado'),
       COUNT(*), SUM(n_mortos),
       ROUND(100.0 * SUM(n_mortos) / COUNT(*), 1)
FROM ocorrencias
WHERE envolve_moto = 1
GROUP BY COALESCE(condicao_meteorologica, 'Não informado')
HAVING COUNT(*) >= 100
ORDER BY dimensao, mortos_por_100_ocorrencias DESC;
