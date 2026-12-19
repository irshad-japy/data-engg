-- Use one window over all people to attach the average.
WITH pay AS
  (SELECT *,
          AVG(salary) OVER() AS benchmark
   FROM employees)
SELECT name,
       salary
FROM pay
WHERE salary > benchmark
ORDER BY id;
