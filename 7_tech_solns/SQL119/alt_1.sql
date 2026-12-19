-- A native full join preserves both kinds of unmatched row in SQLite 3.39 or newer.
SELECT e.name,
       d.dept
FROM employees e
FULL OUTER JOIN departments d ON e.dept = d.dept
ORDER BY 1,
         2;
