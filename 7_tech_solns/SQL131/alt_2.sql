-- A third-place value has exactly two different higher salaries. The correlated count can be expensive.
SELECT DISTINCT e.salary
FROM employees e
WHERE salary IS NOT NULL
  AND
    (SELECT COUNT(DISTINCT salary)
     FROM employees x
     WHERE x.salary > e.salary) = 2;
