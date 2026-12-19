-- Rank newest dates first before comparing to the stored salary.
WITH r AS
  (SELECT *,
          DENSE_RANK() OVER(PARTITION BY id
                            ORDER BY updated DESC) AS pos
   FROM incoming)
SELECT DISTINCT r.id,
                t.salary AS old_salary,
                r.salary AS new_salary
FROM r
JOIN target t ON t.id = r.id
WHERE pos = 1
  AND t.salary <> r.salary
ORDER BY r.id;
