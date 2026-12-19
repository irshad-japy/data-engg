-- Display zero for a missing salary while leaving the source unchanged.
SELECT name,
       COALESCE(salary, 0) AS salary_display
FROM employees
ORDER BY id;
