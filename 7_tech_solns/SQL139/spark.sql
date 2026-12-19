-- Trim spaces around each name and convert the letters to capitals.
SELECT id,
       UPPER(TRIM(' ' || name || ' ')) AS normalized
FROM employees
ORDER BY id;
