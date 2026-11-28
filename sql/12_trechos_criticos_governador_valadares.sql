-- 12 | Trechos (BR + km) de Governador Valadares com mais ocorrências envolvendo moto
SELECT
    br,
    CAST(km AS INTEGER)                                             AS km_inicio,
    COUNT(*)                                                        AS ocorrencias_com_moto,
    SUM(n_mortos)                                                   AS mortos
FROM ocorrencias
WHERE municipio = 'GOVERNADOR VALADARES' AND envolve_moto = 1
GROUP BY br, CAST(km AS INTEGER)
ORDER BY ocorrencias_com_moto DESC, br, km_inicio
LIMIT 10;
