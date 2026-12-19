-- Count distinct pay levels. Skip the first two and take one value. Both 80s consume just one position.
SELECT DISTINCT salary
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1
OFFSET 2;
