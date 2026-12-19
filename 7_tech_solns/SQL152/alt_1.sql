-- Reject anyone outranked by a colleague, including a tie lost by ID.
SELECT name,
       dept,
       salary,
       1 AS rn
FROM employees e
WHERE salary IS NOT NULL
  AND NOT EXISTS
    (SELECT 1
     FROM employees x
     WHERE x.dept IS e.dept
       AND (x.salary > e.salary
            OR (x.salary = e.salary
                AND x.id < e.id)))
ORDER BY dept;
