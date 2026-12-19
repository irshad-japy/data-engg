-- Return a value only when the count is positive.
SELECT CASE
           WHEN COUNT(*) > 0 THEN 100.0 / COUNT(*)
       END AS metric
FROM employees
WHERE dept = 'FIN';
