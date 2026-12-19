-- Count FIN employees. Return null when the divisor is zero.
SELECT CAST(100 AS DOUBLE) / NULLIF(COUNT(*), 0) AS metric
FROM employees
WHERE dept = 'FIN';
