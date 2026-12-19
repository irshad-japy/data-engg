-- Match department codes and exclude employees with no matching row.
SELECT e.name,
       d.label
FROM employees e
JOIN departments d ON e.dept = d.dept
ORDER BY e.id;
