-- 14 | Gravidade por tipo de veículo/envolvido: % de pessoas com óbito ou lesão grave
--      (só pessoas com estado físico informado; testemunhas ficam de fora; mín. 500 pessoas)
SELECT
    CASE
        WHEN tipo_envolvido = 'Pedestre' THEN 'Pedestre'
        WHEN eh_moto = 1                 THEN 'Moto (motocicleta + motoneta)'
        ELSE tipo_veiculo
    END                                                             AS grupo,
    COUNT(*)                                                        AS pessoas,
    SUM(mortos)                                                     AS obitos,
    SUM(CASE WHEN estado_fisico = 'Lesões Graves' THEN 1 ELSE 0 END) AS lesoes_graves,
    ROUND(100.0 * SUM(mortos) / COUNT(*), 1)                        AS pct_obitos,
    ROUND(100.0 * (SUM(mortos) + SUM(CASE WHEN estado_fisico = 'Lesões Graves' THEN 1 ELSE 0 END)) / COUNT(*), 1) AS pct_grave_ou_obito
FROM envolvidos
WHERE tem_pessoa = 1
  AND estado_fisico IS NOT NULL
  AND tipo_envolvido IN ('Condutor', 'Passageiro', 'Pedestre', 'Cavaleiro')
  AND (tipo_veiculo IS NOT NULL OR tipo_envolvido = 'Pedestre')
GROUP BY grupo
HAVING COUNT(*) >= 500
ORDER BY pct_grave_ou_obito DESC;
