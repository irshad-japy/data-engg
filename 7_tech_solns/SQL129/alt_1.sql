-- Attach the department mean with a partitioned window.
WITH pay AS
  (SELECT *,
          AVG(salary) OVER(PARTITION BY dept) AS benchmark
   FROM employees
   WHERE dept IS NOT NULL)
SELECT name,
       salary
FROM pay
WHERE salary > benchmark
ORDER BY id;
