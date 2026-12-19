-- Compare each known salary with the single company average.
SELECT name,
       salary
FROM employees
WHERE salary >
    (SELECT AVG(salary)
     FROM employees)
ORDER BY id;
