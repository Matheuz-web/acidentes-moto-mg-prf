-- 10 | Perfil dos ocupantes de moto: faixa etária e sexo, com % de óbitos
SELECT
    CASE
        WHEN idade IS NULL   THEN '9-Não informada'
        WHEN idade < 18      THEN '1-Até 17'
        WHEN idade <= 24     THEN '2-18 a 24'
        WHEN idade <= 34     THEN '3-25 a 34'
        WHEN idade <= 44     THEN '4-35 a 44'
        WHEN idade <= 59     THEN '5-45 a 59'
        ELSE                      '6-60 ou mais'
    END                                                             AS faixa_etaria,
    COALESCE(sexo, 'Não informado')                                 AS sexo,
    COUNT(*)                                                        AS pessoas,
    SUM(mortos)                                                     AS obitos,
    ROUND(100.0 * SUM(mortos) / COUNT(*), 1)                        AS pct_obitos
FROM envolvidos
WHERE eh_moto = 1 AND tem_pessoa = 1
GROUP BY faixa_etaria, COALESCE(sexo, 'Não informado')
ORDER BY faixa_etaria, sexo;
