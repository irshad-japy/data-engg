-- Subtract one from the first position of each tie and divide by the row count minus one. A singleton scores zero.
SELECT name,
       salary,
       ROUND(PERCENT_RANK() OVER(
                                 ORDER BY salary), 2) AS pr
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary,
         name;
