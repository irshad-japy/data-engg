-- Count people per department first. Apply the threshold to the counts.
SELECT dept,
       COUNT(*) AS n
FROM employees
WHERE dept IS NOT NULL
GROUP BY dept
HAVING COUNT(*) >= 3;
