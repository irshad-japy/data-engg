-- Find the smallest and largest known salaries in one pass.
SELECT MIN(salary) AS low,
       MAX(salary) AS high
FROM employees;
