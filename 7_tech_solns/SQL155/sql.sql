-- Use ID only for unique row numbers. Rank by salary alone so equal salaries remain peers.
SELECT name,
       salary,
       ROW_NUMBER() OVER(
                         ORDER BY salary DESC, id) AS rn,
       RANK() OVER(
                   ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER(
                         ORDER BY salary DESC) AS dr
FROM employees
WHERE salary IS NOT NULL
ORDER BY rn;
