-- Add salaries in ascending order. ROWS advances one person at a time while RANGE includes everyone tied at this salary.
SELECT name,
       salary,
       SUM(salary) OVER(
                        ORDER BY salary, id ROWS UNBOUNDED PRECEDING) AS row_total,
       SUM(salary) OVER(
                        ORDER BY salary RANGE UNBOUNDED PRECEDING) AS range_total
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary,
         id;
