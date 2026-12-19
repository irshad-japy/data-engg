-- Keep unmatched rows from both sides. Show only the department code from the lookup table.
SELECT e.name,
       d.dept
FROM employees e
LEFT JOIN departments d ON e.dept = d.dept
UNION ALL
SELECT NULL,
       d.dept
FROM departments d
LEFT JOIN employees e ON d.dept = e.dept
WHERE e.id IS NULL
ORDER BY 1,
         2;
