-- Compare the beginning of the name to A ignoring ASCII case.
SELECT name
FROM employees
WHERE upper(name) LIKE 'A%';
