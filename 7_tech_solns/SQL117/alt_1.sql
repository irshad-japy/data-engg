-- Look up the unique label individually. A missing code returns null.
SELECT name,

  (SELECT label
   FROM departments d
   WHERE d.dept = e.dept) AS label
FROM employees e
ORDER BY id;
