-- Count higher levels within each department and keep the first two.
WITH ranks AS
  (SELECT name,
          dept,
          salary,
          1 +
     (SELECT COUNT(DISTINCT salary)
      FROM employees x
      WHERE x.dept IS e.dept
        AND x.salary > e.salary) AS dr
   FROM employees e
   WHERE salary IS NOT NULL)
SELECT *
FROM ranks
WHERE dr <= 2
ORDER BY dept,
         dr,
         name;
