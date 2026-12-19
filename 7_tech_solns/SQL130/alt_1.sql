-- Rank distinct levels then use MAX to return one null when rank two is absent.
WITH r AS
  (SELECT salary,
          DENSE_RANK() OVER(
                            ORDER BY salary DESC) AS pos
   FROM employees
   WHERE salary IS NOT NULL)
SELECT MAX(salary) AS second_salary
FROM r
WHERE pos = 2;
