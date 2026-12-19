-- Include both ends of the 60 to 80 interval.
SELECT name,
       salary
FROM employees
WHERE salary BETWEEN 60 AND 80
ORDER BY id;
