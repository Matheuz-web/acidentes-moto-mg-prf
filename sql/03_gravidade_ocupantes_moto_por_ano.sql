-- 03 | Estado físico dos ocupantes de moto (condutor + passageiro) por ano, com % dentro do ano
SELECT
    o.ano,
    COALESCE(e.estado_fisico, 'Não informado')                      AS estado_fisico,
    COUNT(*)                                                        AS pessoas,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY o.ano), 1) AS pct_no_ano
FROM envolvidos e
JOIN ocorrencias o ON o.id = e.id
WHERE e.eh_moto = 1 AND e.tem_pessoa = 1
GROUP BY o.ano, COALESCE(e.estado_fisico, 'Não informado')
ORDER BY o.ano, pessoas DESC;
