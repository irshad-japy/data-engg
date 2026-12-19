-- Use the last position of a tie divided by the population. This counts everyone earning at most this salary.
SELECT name,
       salary,
       ROUND(CUME_DIST() OVER(
                              ORDER BY salary), 2) AS cd
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary,
         name;
