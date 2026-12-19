-- Group identical department codes into one row each.
SELECT dept
FROM employees
WHERE dept IS NOT NULL
GROUP BY dept
ORDER BY dept;
