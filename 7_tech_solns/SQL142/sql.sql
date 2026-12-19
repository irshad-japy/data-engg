-- Count FIN employees. Return null when the divisor is zero.
SELECT 100.0 / NULLIF(COUNT(*), 0) AS metric
FROM employees
WHERE dept = 'FIN';
