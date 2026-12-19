-- Take two people. Break a salary tie by choosing the smaller employee ID first.
SELECT name,
       salary
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC,
         id
LIMIT 2;
