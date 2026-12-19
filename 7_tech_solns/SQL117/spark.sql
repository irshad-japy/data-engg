-- Start with every employee. Leave the label blank when no department matches.
SELECT e.name,
       d.label
FROM employees e
LEFT JOIN departments d ON e.dept = d.dept
ORDER BY e.id;
