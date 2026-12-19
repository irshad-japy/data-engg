-- Remove the highest pay level. The largest remaining value is second, or null if none remains.
SELECT MAX(salary) AS second_salary
FROM employees
WHERE salary <
    (SELECT MAX(salary)
     FROM employees);
