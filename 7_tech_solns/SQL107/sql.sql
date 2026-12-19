-- Look for missing codes. An empty string would be a different value.
SELECT name
FROM employees
WHERE dept IS NULL;
