-- Count distinct pay levels. After two people at rank 2 the next level is 3.
SELECT name,
       salary,
       DENSE_RANK() OVER(
                         ORDER BY salary DESC) AS rnk
FROM employees
WHERE salary IS NOT NULL
ORDER BY rnk,
         name;
