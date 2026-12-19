-- Count every person, then count only populated salary values.
SELECT COUNT(*) AS staff,
       COUNT(salary) AS known
FROM employees;
