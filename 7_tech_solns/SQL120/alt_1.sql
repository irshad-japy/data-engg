-- Look up each manager by primary key. A missing manager returns null.
SELECT e.name,

  (SELECT name
   FROM employees m
   WHERE m.id = e.manager_id) AS manager
FROM employees e
ORDER BY e.id;
