WITH tb_abt AS (

  SELECT  t1.*,
          coalesce(t2.rankdriver, 0)  AS flChampion

  FROM `xiste_silver`.`fs_f1_driver_all` AS t1

  LEFT JOIN `xiste_silver`.`f1_champions` AS t2
  ON t1.driverid = t2.driverid
  AND EXTRACT(YEAR FROM t1.dt_ref) = t2.year

  WHERE  t1.dt_ref >= date('2000-01-01')
  AND t1.dt_ref < date('2026-01-01')

  ORDER BY dt_ref DESC, driverid
)

SELECT * FROM tb_abt