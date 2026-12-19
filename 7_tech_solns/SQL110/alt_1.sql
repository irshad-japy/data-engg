-- Add one for each populated salary.
SELECT COUNT(*) AS staff,
       COUNT(CASE
                 WHEN salary IS NOT NULL THEN 1
             END) AS known
FROM employees;
