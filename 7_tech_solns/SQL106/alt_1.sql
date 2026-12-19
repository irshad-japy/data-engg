-- Compare the first character in uppercase.
SELECT name
FROM employees
WHERE upper(substr(name, 1, 1)) = 'A';
