-- Count higher pay levels instead of individual people.
SELECT name,
       salary,
       1 +
  (SELECT COUNT(DISTINCT salary)
   FROM employees x
   WHERE x.salary > e.salary) AS rnk
FROM employees e
WHERE salary IS NOT NULL
ORDER BY rnk,
         name;
