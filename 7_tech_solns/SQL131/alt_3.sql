-- Group equal amounts before taking the third group.
SELECT salary
FROM employees
WHERE salary IS NOT NULL
GROUP BY salary
ORDER BY salary DESC
LIMIT 1
OFFSET 2;
