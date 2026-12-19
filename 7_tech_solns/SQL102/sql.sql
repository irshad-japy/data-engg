-- Drop unknown departments before taking one copy of each code.
SELECT DISTINCT dept
FROM employees
WHERE dept IS NOT NULL
ORDER BY dept;
