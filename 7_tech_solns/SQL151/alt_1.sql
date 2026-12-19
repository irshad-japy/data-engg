-- Count people ordered before this one, then add one for the current row.
SELECT name,
       salary,
       1 +
  (SELECT COUNT(*)
   FROM employees x
   WHERE x.salary > e.salary
     OR (x.salary = e.salary
         AND x.id < e.id)) AS rn
FROM employees e
WHERE salary IS NOT NULL
ORDER BY rn;
