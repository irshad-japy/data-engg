-- Keep salaries at or above 80, including both employees on the boundary.
SELECT name,
       salary
FROM employees
WHERE salary >= 80
ORDER BY id;
