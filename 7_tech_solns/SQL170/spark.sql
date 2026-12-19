-- Attach the departmental total to every paid employee without collapsing individual rows.
SELECT name,
       dept,
       salary,
       SUM(salary) OVER(PARTITION BY dept) AS dept_total
FROM employees
WHERE salary IS NOT NULL
ORDER BY dept,
         id;
