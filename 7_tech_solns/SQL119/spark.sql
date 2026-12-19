-- Keep unmatched rows from both sides. Show only the department code from the lookup table.
SELECT e.name,
       d.dept
FROM employees e
FULL OUTER JOIN departments d ON e.dept = d.dept
ORDER BY name,
         dept
