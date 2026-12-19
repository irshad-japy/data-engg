-- Replace missing values with an explicit branch.
SELECT name,
       CASE
           WHEN salary IS NULL THEN 0
           ELSE salary
       END AS salary_display
FROM employees
ORDER BY id;
