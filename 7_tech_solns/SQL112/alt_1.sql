-- Repeat each mean on its group before collapsing identical pairs.
SELECT DISTINCT dept,
                AVG(salary) OVER(PARTITION BY dept) AS avg_salary
FROM employees
WHERE dept IS NOT NULL
ORDER BY dept;
