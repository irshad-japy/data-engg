-- Reject a department as soon as an employee matches it.
SELECT dept
FROM departments d
WHERE NOT EXISTS
    (SELECT 1
     FROM employees e
     WHERE e.dept = d.dept)
ORDER BY dept;
