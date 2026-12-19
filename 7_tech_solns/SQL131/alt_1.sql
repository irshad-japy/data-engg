-- Rank distinct pay levels without gaps and change pos to request another rank.
WITH r AS
  (SELECT salary,
          DENSE_RANK() OVER(
                            ORDER BY salary DESC) AS pos
   FROM employees
   WHERE salary IS NOT NULL)
SELECT DISTINCT salary
FROM r
WHERE pos = 3;
