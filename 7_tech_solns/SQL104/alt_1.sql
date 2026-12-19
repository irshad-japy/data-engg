-- Write both inclusive comparisons explicitly.
SELECT name,
       salary
FROM employees
WHERE salary >= 60
  AND salary <= 80
ORDER BY id;
