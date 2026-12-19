-- Match either code using OR.
SELECT name,
       dept
FROM employees
WHERE dept = 'IT'
  OR dept = 'HR'
ORDER BY id;
