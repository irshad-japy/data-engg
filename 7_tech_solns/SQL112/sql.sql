-- Average known pay separately for each named department.
SELECT dept,
       AVG(salary) AS avg_salary
FROM employees
WHERE dept IS NOT NULL
GROUP BY dept
ORDER BY dept;
