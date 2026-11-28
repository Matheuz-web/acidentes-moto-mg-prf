-- 06 | Ocorrências com moto por dia da semana e faixa horária
SELECT
    dia_semana,
    CASE
        WHEN hora BETWEEN 0  AND 5  THEN '1-Madrugada (0h-5h)'
        WHEN hora BETWEEN 6  AND 11 THEN '2-Manhã (6h-11h)'
        WHEN hora BETWEEN 12 AND 17 THEN '3-Tarde (12h-17h)'
        ELSE                             '4-Noite (18h-23h)'
    END                                                             AS faixa_horaria,
    COUNT(*)                                                        AS ocorrencias_com_moto
FROM ocorrencias
WHERE envolve_moto = 1
GROUP BY dia_semana, faixa_horaria
ORDER BY dia_semana, faixa_horaria;
